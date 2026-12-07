#!/usr/bin/env python3
"""Offline use in a real browser: saved files, the offline message, the password, reconnecting and nothing saved."""
from __future__ import annotations

from contextlib import contextmanager
from http.server import ThreadingHTTPServer
import json
from threading import Thread
import time
from urllib.parse import unquote, urlsplit

from browser_smoke import PREFIX, ROOT, Handler

DATA = json.loads((ROOT / "data/vendors.json").read_text(encoding="utf-8"))
COUNT = len(DATA["@graph"])
CARDS = "#vendor-list > li"
OFFLINE = "#vendor-offline:not([hidden])"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


class Server(Handler):
    """The app's server, with switches: no connection at all, a slow one, a server error and a changed data file."""

    down = False
    delay = 0.0
    failing = False
    data: bytes | None = None
    asked: set[str] = set()

    def do_GET(self) -> None:
        if Server.down:
            self.close_connection = True
            return
        if Server.failing:
            self.send_error(503)
            return
        time.sleep(Server.delay)
        path = unquote(urlsplit(self.path).path)
        Server.asked.add(path.removeprefix(PREFIX))
        if Server.data is not None and path == PREFIX + "data/vendors.json":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(Server.data)))
            self.end_headers()
            self.wfile.write(Server.data)
            return
        super().do_GET()


@contextmanager
def server():
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), Server)
    thread = Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{httpd.server_port}{PREFIX}"
    finally:
        httpd.shutdown()
        httpd.server_close()
        thread.join(timeout=5)


def disconnect(context, off: bool) -> None:
    Server.down = off
    context.set_offline(off)


def log_in(page) -> None:
    page.fill("#gate-password", "marincounty")
    page.click(".gate__button")
    page.wait_for_selector("#gate-password", state="detached")


def run() -> None:
    from playwright.sync_api import sync_playwright

    with server() as base_url, sync_playwright() as pw:
        browser = pw.chromium.launch()
        context = browser.new_context()
        context.set_default_timeout(15000)
        page = context.new_page()
        errors: list[str] = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        list_url = base_url + "vendors.html"
        page.goto(base_url)
        log_in(page)
        page.evaluate("navigator.serviceWorker.ready")
        # TEMPORARY: find what hangs on Linux.
        print("sw", page.evaluate("""navigator.serviceWorker.ready.then(r => [r.active && r.active.state,
            !!navigator.serviceWorker.controller])"""), flush=True)
        disconnect(context, True)
        began = time.time()
        pending = {}
        def note(kind, r):
            who = "worker" if r.service_worker else "page"
            print(f"  {time.time() - began:6.2f} {kind} {who} {r.url[-60:]} {r.failure or ''}", flush=True)
        context.on("request", lambda r: (pending.update({r: 1}), note("start ", r)))
        context.on("requestfinished", lambda r: (pending.pop(r, None), note("done  ", r)))
        context.on("requestfailed", lambda r: (pending.pop(r, None), note("failed", r)))
        try:
            page.goto(list_url, timeout=60000)
            print("loaded after", round(time.time() - began, 2), flush=True)
        finally:
            print("pending", [(r.url[-60:], bool(r.service_worker)) for r in pending], flush=True)
        page.wait_for_selector(CARDS)
        print("cards after", round(time.time() - began, 2), flush=True)
        raise SystemExit("TEMPORARY stop after the diagnostic step")
        disconnect(context, False)
        page.goto(base_url)
        page.wait_for_load_state("networkidle")
        page.goto(list_url)
        page.wait_for_selector(CARDS)
        page.wait_for_load_state("networkidle")
        require(not page.locator(OFFLINE).count(), "No offline message while connected")
        saved = set(page.evaluate("""async () => (await (await caches.open('marin-emergency-v1')).keys())
            .map(r => decodeURIComponent(new URL(r.url).pathname))"""))
        missing = {PREFIX + path for path in Server.asked if path != "sw.js"} - saved
        require(not missing, f"Add to FILES in sw.js: {sorted(missing)}")

        # A server error, then a connection too slow to wait for: the saved copy shows.
        for switch, value, back in (("failing", True, False), ("delay", 7.0, 0.0)):
            setattr(Server, switch, value)
            page.goto(list_url)
            page.wait_for_selector(OFFLINE, timeout=45000)
            require(page.locator(CARDS).count() == COUNT, f"Saved data shows when {switch}")
            setattr(Server, switch, back)
        page.goto(list_url, wait_until="networkidle")

        # A new tab with no connection, a month later: password, then the saved list.
        disconnect(context, True)
        page.close()
        page = context.new_page()
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.clock.set_system_time(page.evaluate("Date.now()") / 1000 + 30 * 24 * 60 * 60)
        page.goto(list_url + "?category=PPE")
        require(page.locator("#gate-password").is_visible(), "The password screen opens offline")
        log_in(page)
        page.wait_for_selector(OFFLINE)
        require(page.locator(f"{CARDS}:visible").count() == 2, "Saved data filters offline")
        require(page.locator("#vendor-updated").inner_text().startswith("Last updated: "), "Last update is shown offline")

        # A vendor's page opens offline too, from its card.
        page.locator(f"{CARDS}:visible h3 a").first.click()
        page.wait_for_selector("#vendor-page:not([hidden])")
        page.wait_for_selector(OFFLINE)
        require(page.locator("#vendor-contacts a").count() > 0, "Contacts are available offline")
        page.go_back()
        page.wait_for_selector(f"{CARDS}:visible")

        # The connection returns with newer data.
        changed = json.loads(json.dumps(DATA))
        changed["@graph"][0]["name"] = "Example Vendor Changed"
        Server.data = json.dumps(changed).encode()
        disconnect(context, False)
        page.wait_for_selector(f"{CARDS} h3 a:text-is('Example Vendor Changed')", state="attached")
        page.wait_for_selector("#vendor-offline", state="hidden")
        require(page.locator(CARDS).count() == COUNT, "The list is redrawn, not added to")
        require("?category=PPE" in page.url and page.locator(f"{CARDS}:visible").count() == 2, "The filter is kept")

        # Newer data replaced the saved copy.
        disconnect(context, True)
        page.goto(list_url)
        page.wait_for_selector(f"{CARDS} h3 a:text-is('Example Vendor Changed')")
        page.wait_for_selector(OFFLINE)

        # The app is saved but the vendor data is not. (Still offline, so nothing saves it again.)
        page.evaluate("""async () => (await caches.open('marin-emergency-v1'))
            .delete(new URL('data/vendors.json', location.href).href)""")
        page.goto(list_url)
        page.wait_for_selector("#vendor-unsaved:not([hidden])")
        require(not page.locator(CARDS).count(), "No cards without data")
        require(page.locator("#vendor-error").is_hidden(), "One message, not two")

        # The home page opens offline too.
        page.goto(base_url)
        page.wait_for_selector(".directory-card")

        require(not errors, "; ".join(errors))
        browser.close()
    print("Browser offline use: PASS")


if __name__ == "__main__":
    run()

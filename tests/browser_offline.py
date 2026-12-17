#!/usr/bin/env python3
"""Emergency's own offline use in a real browser: the password, saved vendor data, reconnecting and no saved data.

The shared test (vendor/marinos/browser-pwa.py) covers the rest: the saved file list, a server error, a slow connection,
the shell's messages and updates.
"""
from __future__ import annotations

from contextlib import contextmanager
from http.server import ThreadingHTTPServer
import json
from threading import Thread
from urllib.parse import unquote, urlsplit

from browser_smoke import PREFIX, ROOT, Handler

DATA = json.loads((ROOT / "data/vendors.json").read_text(encoding="utf-8"))
COUNT = len(DATA["@graph"])
CARDS = "#vendor-list > li"
# No connection: the shell's status line says so, and the app's own message stays hidden, so it is said once.
SHELL_LINE = ".marinos-pwa__line:not([hidden])"
SAVED = "#vendor-saved:not([hidden])"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


class Server(Handler):
    """The app's server, with switches: no connection at all and a changed data file."""

    down = False
    failing = False
    data: bytes | None = None

    def do_GET(self) -> None:
        if Server.down:
            self.close_connection = True
            return
        if Server.failing:
            self.send_error(503)
            return
        path = unquote(urlsplit(self.path).path)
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


def offline_said(page) -> None:
    """The shell says the app is offline, once: the app's own message is hidden."""
    page.wait_for_function("(sel) => [...document.querySelectorAll(sel)].some((l) => l.textContent.startsWith(\"You're offline.\"))", arg=SHELL_LINE)
    require(not page.locator(SAVED).count(), "One offline message, the shell's")


def log_in(page) -> None:
    page.fill("#gate-password", "marincounty")
    page.click(".gate__button")
    page.wait_for_selector("#gate-password", state="detached")


def saved_for_offline(page) -> None:
    """The visit is over: the page has loaded and the service worker is active and in charge of it.

    Cutting the connection any sooner is a race: logging in reloads the page, and on a slower machine the reload and the
    worker's start were still going.
    """
    page.wait_for_load_state("load")
    page.wait_for_function("() => navigator.serviceWorker.controller?.state === 'activated'")
    page.wait_for_load_state("networkidle")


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
        saved_for_offline(page)
        # A visit to the home page is enough: the vendor list opens offline.
        disconnect(context, True)
        page.goto(list_url)
        page.wait_for_selector(CARDS)
        disconnect(context, False)
        page.goto(list_url)
        page.wait_for_selector(CARDS)
        page.wait_for_load_state("networkidle")
        require(not page.locator(SAVED).count() and not page.locator(SHELL_LINE).count(), "No offline message while connected")

        # Connected, but the server fails: the saved copy shows, and the app says why.
        Server.failing = True
        page.goto(list_url, timeout=60000)
        page.wait_for_selector(SAVED, timeout=45000)
        require(page.locator(CARDS).count() == COUNT, "Saved data shows when the server fails")
        require(not page.locator(SHELL_LINE).count(), "The shell does not say offline while connected")
        Server.failing = False
        page.goto(list_url, wait_until="networkidle")
        require(not page.locator(SAVED).count(), "The saved-copy message goes when the server answers")

        # The app fully closed and opened again with no connection, a month later: password, then the saved list.
        disconnect(context, True)
        page.close()
        page = context.new_page()
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.clock.set_system_time(page.evaluate("Date.now()") / 1000 + 30 * 24 * 60 * 60)
        page.goto(list_url + "?category=PPE")
        require(page.locator("#gate-password").is_visible(), "The password screen opens offline")
        log_in(page)
        offline_said(page)
        require(page.locator(f"{CARDS}:visible").count() == 2, "Saved data filters offline")
        require(page.locator("#vendor-results .results-updated").inner_text().startswith("Last updated: "), "Last update is shown offline")

        # A vendor's page opens offline too, from its card.
        page.locator(f"{CARDS}:visible h3 a").first.click()
        page.wait_for_selector("#vendor-page:not([hidden])")
        offline_said(page)
        require(page.locator("#vendor-page section a").count() > 0, "Contacts are available offline")

        # The connection returns with newer data while a vendor's page is open: it and the list are drawn again.
        opened = page.url.split("vendor=")[1]
        changed = json.loads(json.dumps(DATA))
        changed["@graph"][0]["name"] = "Example Vendor Changed"
        next(v for v in changed["@graph"] if v["identifier"] == opened)["contactPoint"][0]["name"] = "Example Contact Changed"
        Server.data = json.dumps(changed).encode()
        disconnect(context, False)
        page.wait_for_selector("#vendor-page dd:text-is('Example Contact Changed')")
        page.go_back()
        page.wait_for_selector(f"{CARDS}:visible")
        page.wait_for_selector(f"{CARDS} h3 a:text-is('Example Vendor Changed')", state="attached")
        require(not page.locator(SAVED).count(), "No saved-copy message once newer data is in")
        require(page.locator(CARDS).count() == COUNT, "The list is redrawn, not added to")
        require("?category=PPE" in page.url and page.locator(f"{CARDS}:visible").count() == 2, "The filter is kept")

        # Newer data replaced the saved copy.
        disconnect(context, True)
        page.goto(list_url)
        page.wait_for_selector(f"{CARDS} h3 a:text-is('Example Vendor Changed')")
        offline_said(page)

        # The app is saved but the vendor data is not. (Still offline, so nothing saves it again.)
        page.evaluate("""async () => {
            const name = (await caches.keys()).find((n) => n.startsWith('marin-emergency:'));
            await (await caches.open(name)).delete(new URL('data/vendors.json', location.href).href);
        }""")
        page.goto(list_url)
        page.wait_for_selector("#vendor-unsaved:not([hidden])")
        require(not page.locator(CARDS).count(), "No cards without data")
        require(page.locator("#vendor-error").is_hidden(), "One message, not two")

        # The home page opens offline too.
        page.goto(base_url)
        page.wait_for_selector("#start .app-card")

        require(not errors, "; ".join(errors))
        browser.close()
    print("Browser offline use: PASS")


if __name__ == "__main__":
    run()

#!/usr/bin/env python3
"""The vendor lookup in a real browser: the list, filter, search, sort, each vendor's page and narrow screens."""
from __future__ import annotations

import json

from browser_smoke import ROOT, configure, serve

DATA = json.loads((ROOT / "data/vendors.json").read_text(encoding="utf-8"))
VENDORS = DATA["@graph"]
CARDS = "#vendor-list > li:visible"
LARGE = "size => { document.documentElement.style.fontSize = size; document.body.style.letterSpacing = '0.05em'; }"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def names(page) -> list[str]:
    return page.locator(f"{CARDS} h3").all_inner_texts()


def run() -> None:
    from playwright.sync_api import sync_playwright

    ordered = sorted(v["name"] for v in VENDORS)
    ppe = sorted(v["name"] for v in VENDORS if "PPE" in v["keywords"])
    with serve() as base_url, sync_playwright() as pw:
        list_url = base_url + "vendors.html"
        browser = pw.chromium.launch()
        context = browser.new_context(viewport={"width": 1280, "height": 900})
        context.add_init_script("try { sessionStorage.setItem('marin-emergency-unlocked', '1') } catch (e) {}")
        problems, _ = configure(context, base_url)
        page = context.new_page()
        # The home page is a grid of cards; Vendors opens the list.
        page.goto(base_url, wait_until="networkidle")
        require(page.locator("#start .app-card h2").all_inner_texts() == ["Vendors"], "The home page has the Vendors card")
        require(not page.locator("#vendor-list").count(), "The list is not on the home page")
        page.get_by_role("link", name="Vendors", exact=True).click()
        page.wait_for_url("**/vendors.html")
        page.wait_for_selector(CARDS)
        require(names(page) == ordered, "Every vendor is listed, A to Z")
        page.wait_for_function("() => document.getElementById('vendor-results')?.lineText?.()")
        line = page.evaluate("document.getElementById('vendor-results').lineText()")
        require(line == f"{len(VENDORS)} results", f"Count line: {line}")
        require(page.locator('#start marin-actions[context="page"]').count() == 1
                and page.locator(".action-toolbar > marin-sort + marin-actions").count() == 1,
                "One group of action buttons, with Sort")
        require(page.locator("#vendor-results .results-updated").inner_text().startswith("Last updated: "), "Last update is shown")
        body = page.locator("#start").inner_text()
        require("This is a demonstration." in body, "The notice is shown")
        require("Only authorized staff" not in body, "The removed line stays removed")
        require("$" not in body, "No money is shown")
        require(page.locator("#vendor-list").locator("input, select, details, a[href^='tel:']").count() == 0, "The list is read-only")
        actions = page.locator("#vendor-list > li").first.locator("[data-marin-action]").evaluate_all("els => els.map(e => e.dataset.marinAction)")
        require(actions == ["copy", "share"], f"A card's buttons: {actions}")

        page.get_by_role("button", name="Name, Z to A").click()
        require(names(page) == ordered[::-1], "Z to A")
        page.get_by_role("button", name="Name, A to Z").click()

        page.goto(f"{list_url}?category=PPE", wait_until="networkidle")
        page.wait_for_selector(CARDS)
        require(names(page) == ppe, f"Category filter: {names(page)}")
        require(page.evaluate("document.getElementById('vendor-results').lineText()") == f"{len(ppe)} results / PPE", "Count line names the category")

        page.goto(list_url, wait_until="networkidle")
        page.wait_for_selector(CARDS)
        search = page.locator("#vendor-search")
        search.fill("example vendor c")
        page.wait_for_function("() => document.querySelectorAll('#vendor-list > li:not([hidden])').length === 1")
        require(names(page) == ["Example Vendor C"], "Search by name")
        search.fill("nothing like this")
        page.wait_for_selector("#vendor-none:not([hidden])")
        require(not names(page), "No cards when nothing matches")

        # A card opens the vendor's own page, which holds its contacts.
        first = VENDORS[0]
        page.goto(list_url, wait_until="networkidle")
        page.wait_for_selector(CARDS)
        links = page.locator("#vendor-list h3 a")
        require(links.count() == len(VENDORS), "Every card is a link")
        require(not page.locator("#vendor-list a[href^='tel:'], #vendor-list a[href^='mailto:']:not(marin-actions a)").count(), "Contacts are on the vendor page")
        page.get_by_role("link", name=first["name"], exact=True).click()
        page.wait_for_url(f"**/vendors.html?vendor={first['identifier']}")
        page.wait_for_selector("#vendor-page:not([hidden])")
        page.wait_for_function("() => document.activeElement.localName === 'h1'")
        require(page.locator("main h1").inner_text() == first["name"] and page.locator("h1").count() == 1, "One heading, the vendor")
        require(page.title() == f"{first['name']} | Marin Emergency", "The tab names the vendor")
        shown = page.locator("#vendor-page").inner_text()
        for value in [*first["keywords"], *(c[k] for c in first["contactPoint"] for k in ("name", "email")),
                      *(c["telephone"].removeprefix("+1-") for c in first["contactPoint"])]:
            require(value in shown, f"{first['name']} is missing {value}")
        require(page.locator("#vendor-page > dl.details > dt").all_inner_texts() == ["Categories", "Last updated"], "The facts are a details list")
        require("$" not in shown, "No money is shown")
        page.go_back()
        page.wait_for_function("name => document.activeElement.textContent === name", arg=first["name"])
        require(page.url == list_url and page.locator("#vendor-page").is_hidden(), "Back returns to the list, on the same card")

        for vendor in VENDORS:
            page.goto(f"{base_url}vendors.html?vendor={vendor['identifier']}", wait_until="networkidle")
            page.wait_for_selector("#vendor-page:not([hidden])")
            hrefs = page.locator("#vendor-page section a").evaluate_all("links => links.map(a => a.getAttribute('href'))")
            expected = [value for c in vendor["contactPoint"] for value in (
                "tel:" + c["telephone"].replace("-", "") if "telephone" in c else None,
                "mailto:" + c["email"] if "email" in c else None) if value]
            require(hrefs == expected, f"{vendor['name']}: call and email links: {hrefs}")
            text = page.locator("#vendor-page section").inner_text()
            for key, words in (("telephone", "Phone number not available"), ("email", "Email address not available")):
                require(text.count(words) == sum(key not in c for c in vendor["contactPoint"]), f"{vendor['name']}: {words}")
            for link in page.locator("#vendor-page section a").all():
                require(link.bounding_box()["height"] >= 44, "A link is tall enough to tap")
        link = page.locator("#vendor-page section a").first
        require("email" in link.text_content().lower() or "phone" in link.text_content().lower(), "The link says its kind")

        # A category on a vendor's page opens the list filtered to it.
        for category in sorted({k for v in VENDORS for k in v["keywords"]}):
            vendor = next(v for v in VENDORS if category in v["keywords"])
            expected = sorted(v["name"] for v in VENDORS if category in v["keywords"])
            page.goto(f"{base_url}vendors.html?vendor={vendor['identifier']}", wait_until="networkidle")
            page.locator("#vendor-page > dl.details").get_by_role("link", name=category, exact=True).click()
            page.wait_for_function("() => document.getElementById('vendor-results')?.lineText?.()")
            require(names(page) == expected, f"{category}: {names(page)}")
            require(page.evaluate("document.getElementById('vendor-results').lineText()").endswith(f"/ {category}"), f"{category} is the chosen filter")

        page.goto(f"{base_url}vendors.html?vendor=nothing", wait_until="networkidle")
        page.wait_for_selector("#vendor-page [role=alert]")
        require(page.locator("#vendor-page").inner_text() == "This vendor is not in the list. All vendors" and not page.locator("#vendor-lookup").is_visible(), "An unknown vendor says so")

        require(not problems, "; ".join(problems))

        for width in (320, 360, 768):
            page.set_viewport_size({"width": width, "height": 800})
            for path, ready in (("", "#start .app-card"), ("vendors.html", CARDS), (f"vendors.html?vendor={first['identifier']}", "#vendor-page:not([hidden])")):
                page.goto(base_url + path, wait_until="networkidle")
                page.wait_for_selector(ready)
                require(page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"),
                        f"Sideways scrolling at {width}px: {path or 'home'}")
        # Long email addresses wrap on the narrowest phone, at 200% text, with letters a little wide: fonts are wider on some systems.
        page.set_viewport_size({"width": 320, "height": 700})
        for vendor in VENDORS:
            page.goto(f"{base_url}vendors.html?vendor={vendor['identifier']}", wait_until="networkidle")
            page.wait_for_selector("#vendor-page section dd")
            for size in ("100%", "200%"):
                page.evaluate(LARGE, size)
                require(page.evaluate("document.documentElement.scrollWidth <= innerWidth"),
                        f"Sideways scrolling at 320px, {size} text: {vendor['name']}")
        for path, ready in (("", "#start .app-card"), ("vendors.html", CARDS), ("vendors.html?vendor=nothing", "#vendor-page [role=alert]")):
            page.goto(base_url + path, wait_until="networkidle")
            page.wait_for_selector(ready)
            page.evaluate(LARGE, "200%")
            require(page.evaluate("document.documentElement.scrollWidth <= innerWidth"), f"Sideways scrolling at 320px, 200% text: {path or 'home'}")
        require(page.locator("[role=status] > #vendor-saved").count() == 1, "The saved-copy message is announced")
        browser.close()
    print("Browser vendor lookup: PASS")


if __name__ == "__main__":
    run()

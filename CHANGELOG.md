# Changelog

Tracks changes to `marin-app-template` itself — repository structure, starter shell, scaffolding, and documentation. This is separate from `platform.shell` in `marin.yml`, which pins the vendored Marin App Shell runtime.

Existing applications do not automatically inherit these changes. Template changes only affect projects created after the change; see `TEMPLATE_VERSION` and the README's "Project manifest and versions" section.

## 2.0.37

- Add a `discovery/` folder for a new project's source documents. Git ignores everything in it but its `README.md`. The README points to the `marin-new-project` skill and no longer lists old shell and template version numbers.

## 2.0.36

- The starter is on App Shell 2.22.0: Sort buttons come from the shell's `<marin-sort>`, which keeps the order in the address and tells screen readers when it changes, and table headers sort with no code of the app's own.

## 2.0.35

- The starter is on App Shell 2.21.2: an app can name its own action formats ("CSV, Programs"), a format can say what to do when it cannot be made yet, and copied page text leaves the action buttons out.

## 2.0.34

- The starter is on App Shell 2.21.1. Its page has the shared action buttons below the title (`<marin-actions context="page">`: Share, Bookmark and Print, plus Copy and Download of the start section), in the order Copy, Download, Share, Bookmark, Print, RSS, Expand, 44 pixels square and 8 pixels apart. Menus close when focus leaves them, and tinted states (a focused menu item, a pressed button, the current tab) reach 7:1.
- `scripts/check.sh` runs `audit-actions.py`, which lists a page with no page group and any Copy, Download, Share, Bookmark, Print, RSS or Expand button built by hand.

## 2.0.33

- The starter is on App Shell 2.20.0. Every phone, email, file and outside link gets an icon and words that say what it does, and outside links open in the same tab. `scripts/check.sh` runs `audit-links.py`, which lists hand-written "opens in a new tab" words, `target="_blank"` on outside links, hand-drawn icons in phone, email and file links, and `tel:` links that are not `+1` and ten digits.
- `tests/browser_smoke.py` finds the Updates commit by its link name, "Shell integration smoke test (external site)", and checks its icon and that it opens in the same tab. Why: the commit title links to GitHub, so the shell now adds the outside-site words, and the exact text match no longer found it.

## 2.0.32

- Add `.github/workflows/check.yml` and `tests/requirements.txt`. The check runs `bash scripts/check.sh --browser` in Playwright's container (`mcr.microsoft.com/playwright/python`, the same version as the `playwright` pin) with a 20-minute limit. Why: `playwright install --with-deps chromium` downloads Chromium's system packages from the Ubuntu mirror, which once took over 10 minutes and left the check hanging. When you change the `playwright` pin, change the container tag to match.

## 2.0.31

- The starter is on App Shell 2.18.0. Its header check asks the home page's browser tab title to end in " | Marin County"; the starter's title already does (`APP_NAME | Marin County`).

## 2.0.30

- The starter is on App Shell 2.17.0, and `scripts/check.sh` runs `build-home.py --check` (it does nothing until the app has a `home.json`). `docs/development.md` says a home page's cards come from `home.json`, never typed into the page. Why: Marin Pulse's and Marin Docs' cards were hand-written and could drift.

## 2.0.29

- The starter is on App Shell 2.16.2, and `scripts/check.sh` runs `audit-header.py` next to `audit-footer.py`. A page below the home page sets `data-app-root` on `<body>`, and the app name links there with no script of its own. Why: every page draws the shared header and footer, and the two audits keep an old header, breadcrumb or footer from coming back.

## 2.0.28

- `index.html` has a comment above the footer that names `feedback-url` (the app's own feedback form) and `app-url` (a page below the home page). Why: the settings existed since App Shell 2.14.0 but nothing in the starter showed them.

## 2.0.27

- The starter is on App Shell 2.14.1 and has no `<marin-app-feedback>` tag: the footer draws the feedback link. `docs/development.md` names `feedback-url` (an app's own form) and `app-url` (pages below the home page). Why: the shell now shows one bordered "Share your {app name} feedback" link above the footer border, not a floating button. **Existing apps:** remove the tag and install shell 2.14.1; `tests/validate_template.py` no longer expects it.

## 2.0.26

- `docs/development.md` "Accessibility and loading": the rule for large data is now to put the first items in the page when it is built, not to fetch a small preview file first. Why: Marin Mentions scored 67 to 69 on PageSpeed with a preview file and 99 to 100 with cards in the page.

## 2.0.25

- The starter is on App Shell 2.12.3, and `docs/development.md` "Accessibility and loading" adds two rules: large data comes after the first content, and a library loads when its feature is used (with `defer` for the rest). Why: Marin Mentions scored 67 with a preview that was requested together with the full file, and five apps loaded libraries most visitors never used.

## 2.0.24

- The starter is on App Shell 2.12.2, and `docs/development.md` "Accessibility and loading" adds three rules: controls do not wait for slow data, a long list is drawn a batch at a time with one Show more wording, and a card list under the page title has a visually hidden `h2`. Why: Marin Mentions drew 168,000 elements and could not be scored, Marin Meeting Meter waited 13 seconds for data before it showed anything, and Marin Software scored 98 for a missing heading.

## 2.0.23

- The starter is on App Shell 2.12.0, and `docs/development.md` says to put `data-loading` on a block that data fills. Why: content that arrived later pushed the page in five apps.

## 2.0.22

- The starter is on App Shell 2.11.1: a visually hidden heading gets no `#` link.

## 2.0.21

- The starter is on App Shell 2.11.0 and `scripts/check.sh` runs `audit-a11y.py`. `main` has `tabindex="-1"` in the HTML. `docs/development.md` has a new "Accessibility and loading" section, and an app may now write its own `#app-status-message` when people need to read it (the one the shell adds is hidden). Why: Lighthouse found skipped headings, a field with no name, a missing main landmark and pages that jumped as they loaded, and a new app should start without them.

## 2.0.20

- `docs/development.md` has a new "Home page" section. It says an app whose home page lists things keeps the starter's `main.container.app-main`, puts `.home-search` first and the cards in `.directory-grid` of `.app-card.directory-card`, and writes none of that CSS (App Shell 2.10.0 and later). Why: Marin OS, Marin Docs and Marin Pulse each had their own copy and sat 8px apart, and the layout is now shared, so a new app should start from it.

## 2.0.19

- `docs/development.md` has a new "Adding steps (only if the whole app is a sequence of steps)" section. It points an app whose whole workflow is a sequence (the shell makes its Previous and Next buttons) at the shell's steps layout (App Shell 2.5.0 and later) and at `marin-spec`, and says not to write step, progress or "On this page" code. Why: most apps have no steps, so the starter stays without them, and an app that does need them should use the shell's one version, not copy Marin Spec's.

## 2.0.18

- `docs/development.md` "Adding documents in a set": the buttons at the end of a section are the standard Copy link and Copy menu scoped to the section (Text, HTML, Markdown, Citation), not separate "Copy citation" and "Copy text" buttons. Every copy and download function is an item in a Copy or Download menu. Why: a separate button for each function breaks the one pattern people learn, and a menu item keeps it in one place.

## 2.0.17

- `docs/development.md` "Adding documents in a set": a document people quote has Citation in its Copy menu and, at the end of each numbered section, its own Copy citation and Copy text buttons. Why: a copy function hidden only in a menu at the top is not found, so the buttons go where the reader finishes a section.

## 2.0.16

- `docs/development.md` "Adding documents in a set": a set that defines terms has one glossary page for the set, built from its `DefinedTerm` data, with a "Reference" group in the left navigation. Why: an app that adds a set of documents should build its glossary the same way, not write one by hand or share one list across sets.

## 2.0.15

- `docs/development.md` has a new "Adding documents in a set, or search that reads text (only if the app needs them)" section. It points an app with guides, regulations or procedures at the standards for the left navigation, the previous and next links, the list page of cards, and search results that show a line of text with the matched words marked, and at `marin-docs` as the reference. Why: most apps have none of this, so the starter stays without it, and an app that does need it follows the standards instead of building its own navigation or copying another app's pages.

## 2.0.14

- `docs/development.md` "Adding a filter column": filters are multi-select (checkboxes) by default; a drop-down or radio choice is only for choices that exclude each other, such as a time range or a year.

## 2.0.13

- Update the vendored Marin App Shell to 2.0.0 and pin `platform.shell: 2.0.0`. The shell now draws an app's filter column from a `filters.json`, so an app that needs one no longer writes the markup.
- `scripts/check.sh` runs `vendor/marinos/audit-filter-column.py --fail`. The starter has no filter column, so it lists nothing; it is there so an app that adds a hand-written column fails its own check.
- `docs/development.md` has an "Adding a filter column (only if the app needs one)" section. Why: most apps have no list to filter, so the starter stays without a filter column, and an app that does need one follows this section instead of copying another app's sidebar.

## 2.0.12

- Update the vendored Marin App Shell to 1.23.0 and pin `platform.shell: 1.23.0`. A solid button is now Marin Blue instead of Pico's stock blue, the arrow the shell draws on a solid button is sized for you, and the Feedback link is a named landmark. Why: a new app would otherwise start on the old blue and have to size the arrow itself.

## 2.0.11

- Update the vendored Marin App Shell to 1.18.0 and pin `platform.shell: 1.18.0`. Pressed and hovered quiet buttons now meet the 4.5:1 text contrast minimum in light mode.
- `scripts/check.sh` now runs the button audit from `vendor/marinos/audit-buttons.py`, which ships with the shell, and the template's own copy (`scripts/audit-buttons.py`) is removed. Why: the copy had to be refreshed by hand whenever the shell's audit changed; the vendored one always matches the installed shell and updates when the shell is installed.

## 2.0.10

- Update the vendored Marin App Shell to 1.17.1 and pin `platform.shell: 1.17.1`. The shell now has one look for every kind of button and bundles Lucide icons that a button can draw with `data-icon="name"`. Why: a new app would otherwise start on a shell that lacks the current button styles.
- Add a button audit and run it from `scripts/check.sh` (`--fail`). It lists any button that does not follow the Marin button standard (Pico's `secondary`, `outline` and `contrast` classes, `link-button`, bare buttons). A new app that adds an old-style button now fails its check. The script is a copy of the one in `marin-app-shell`; refresh it when the shell's changes.
- Standard: `marin-digital-standards/product-design/interaction-design.md` ("Buttons"); how to build each kind: `marin-app-shell/docs/components.md`.

## 2.0.9

- Update the vendored Marin App Shell to 1.12.2 and pin `platform.shell: 1.12.2`. Loading messages in the Security, Accessibility, Tech and Updates sections now say "Loading {app name}…". An app's own loading text should use the same wording; the shell exposes `window.MarinAppShell.loadingMessage()` for it.

## 2.0.8

- Update the vendored Marin App Shell to 1.12.1 and pin `platform.shell: 1.12.1`. The shell now builds on Marin UI 1.25.0 and no longer carries its own copy of the banner colors. Nothing looks different.

## 2.0.7

- Update the vendored Marin App Shell to 1.12.0 and pin `platform.shell: 1.12.0`. The MarinOS banner at the top of the page now has the same background and text colors as the footer in light and dark mode, instead of solid black.

## 2.0.6

- Update the vendored Marin App Shell to 1.11.1 and pin `platform.shell: 1.11.1`. The Security and Accessibility sections now link `security.txt` and the WCAG 2.2 standard once each instead of twice.

## 2.0.5

- Update the vendored Marin App Shell to 1.11.0 and pin `platform.shell: 1.11.0`. The shell now builds on Marin UI 1.24.0 and no longer carries its own copies of fixes Marin UI contains. The visible changes are the dark-mode Beta badge, which now uses the lighter blue text Marin UI intended, and the floating Feedback button, which hides while the footer is on screen so it cannot cover footer links.

## 2.0.4

- Update the vendored Marin App Shell to 1.10.1 and pin `platform.shell: 1.10.1`. Form control borders (text and date inputs, selects, checkboxes, radio buttons) now reach 3:1 contrast in light and dark mode.

## 2.0.3

- Allow the shell's Accessibility score and Tech data requests (`marin-os/data/lighthouse.json` and `marin-os/data/tech.json`) in the starter `security.json` and its generated CSP meta tag. Without them, those sections could not load on deployed apps.
- Update the browser integration test to match Marin App Shell 1.10.0: the Tech footer link, the app title as the only home link, and the Security section's "Built for" text. The test had been failing since the shell moved on.
- Document that the shell reads score and Tech data from `http://localhost:8935` when served locally, which the app's CSP blocks; the test ignores those messages.
- Correct the README's description of the header home link.

## 2.0.2

- Update `marin.yml`'s starter `project.status` from `prototype` to `alpha`, matching MarinOS's new app status enum (`alpha`/`beta`/`live`) — see `marin-os`'s `#status` page. `prototype` is no longer a recognized value.

## 2.0.1

- Update the vendored Marin App Shell from 1.0.1 to 1.1.1 and pin `platform.shell: 1.1.1`.
- Synchronize the shell-managed local font and Lucide icon assets using the App Shell installer while preserving template-owned assets and application scaffolding.
- Adopt the App Shell 1.1.1 installer behavior that updates an existing `marin.yml` `platform.shell` value as part of the validated, rollback-protected installation.
- Update starter and developer documentation to reflect the current shell installation and upgrade workflow.
- Keep the existing Marin App Shell component structure, starter placeholders, CSP/referrer-policy metadata, security tooling, and application-specific CSS/JavaScript unchanged.
- This is a maintenance update to the template. Existing applications continue to upgrade their pinned Marin App Shell independently.

## 2.0.0

- Replace copied banner, header, navigation, information sections, footer, and Feedback markup with the five Marin App Shell web components. Preserve the `APP_*` starter placeholders and app-owned About/Accessibility content.
- Vendor the unmodified Marin App Shell 1.0.1 distribution and pin `platform.shell: 1.0.1`. The shell includes the Pico/shared UI baseline and the header identity link to `./`.
- Remove the legacy `shared/` runtime, standalone Pico stylesheet, `BRAND_VERSION`, and unused starter icon files. Keep existing font assets and security reporting/review metadata unchanged.
- Load the shell before the app with deferred scripts. Keep `#start` as the default workflow, add a JavaScript-disabled message, and let the shell create standard navigation and status infrastructure.
- Rewrite starter/developer/agent guidance for component-owned markup and versioned shell upgrades. Add license notices and structural, integrity, and optional browser checks.
- Emit static CSP and referrer-policy meta tags from `security.json` before resource loading. Add explicit shell feed and data-image allowances, keep script/style/font sources local, and retain the documented header-only gaps.
- Add an idempotent security-meta emitter, read-only consistency checks, offline regression tests, and browser CSP enforcement probes.
- This is a breaking starter-layout change, not a required version migration for already deployed apps. Existing apps upgrade their pinned shell independently.

## 1.2.1

- Expand the standard footer into local-app navigation: plain-text app name plus **About**, **Security**, **Accessibility**, and **Updates**, with **MarinOS** on its own line.
- Keep the informational destinations as hash-routed sections within `index.html`; add the standard `#accessibility` section alongside the existing About, Updates, and Security sections.
- Keep **About** and **Updates** in the application header navigation and remove the default **Start** header item.
- Add responsive footer styles in `shared/app-brand.css`.

## 1.2.0

- Add security setup so new apps start compliant with the MarinOS security standard: a starter `security.json` (the `internal` profile, with `APP_OWNER` placeholders), `SECURITY.md`, a generated `.well-known/security.txt`, a `#security` section wired to the shared renderer in `marin-ui` 1.18.0, an About → Security link, and a README "Security" section. Nothing here needs `APP_NAME`-style identity fields — `marin.yml` already owns identity.
- Add an empty `.nojekyll` file. Apps deployed from a branch (GitHub Pages' default "legacy" build) otherwise skip dot-folders, so `.well-known/security.txt` returned 404. Do not delete it.

## 1.1.0

- Add `marin.yml`, a machine-readable project manifest (owner, status, `marin-ui`/template versions) using the same `APP_NAME`/`APP_DESCRIPTION`/`APP_OWNER`/`APP_REPO` placeholder convention as `index.html` and `README.md`.
- Add `AGENTS.md`, documenting the template repo itself for anyone or any agent working on the template directly. New apps get their own app-shaped `AGENTS.md` as part of the build workflow, not a copy of this one — see `marin-skills/marin-app-builder/SKILL.md`.

## 1.0.0

- Initial template: starter `index.html` shell, `assets/app.css` and `assets/app.js`, vendored `marin-ui` bundle, `docs/development.md`, PR template.

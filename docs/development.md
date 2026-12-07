# Development

## Run locally

From the repository root:

```bash
python3 -m http.server 8765 --bind 127.0.0.1
```

Open `http://127.0.0.1:8765/`. Stop the server with Ctrl+C. There is no app build step, package-manager requirement, or production Node runtime. Do not use `file://` for integration testing: the shell fetches the local `security.json` and optionally the MarinOS catalog and GitHub Updates data.

## Customize the starter

Replace identity placeholders in app-owned files, including the security owner fields. Do not rewrite the vendored shell. The template deliberately leaves `repo="APP_REPO"`; replace it before expecting real Updates data. A bare repository slug uses the `marincountygov` organization; the component also accepts `owner/repo`.

Keep this order in the document head:

```html
<link rel="stylesheet" href="vendor/marinos/marinos.css">
<link rel="stylesheet" href="assets/app.css">
<script src="vendor/marinos/marinos.js" defer></script>
<script src="assets/app.js" defer></script>
```

Place any application libraries before the script that consumes them, preserving deferred execution order. Do not load the old `shared/app-shell.js`, `shared/app-brand.css`, or a separate `vendor/pico.min.css` alongside the shell.

The body contains the banner, header, `main#main`, and footer components; the footer draws the feedback link. An app with its own feedback form sets `feedback-url` on `marin-app-footer`; a page below the home page sets `app-url`. Inside `main#main`, keep the app-owned `#start` section first and `<marin-app-info>` after it. Keep all component hosts in the initial HTML: shell version 1 initializes its shared behaviors once, not after later dynamic component insertion.

### Application-owned content

Replace the starter workflow and edit the inert content templates:

```html
<marin-app-info app-name="APP_NAME" repo="APP_REPO" security-src="security.json">
  <template data-about>
    <p>Explain the app's purpose, intended users, and limitations.</p>
  </template>
  <template data-accessibility>
    <p>Document tested support, known issues, and reporting instructions.</p>
  </template>
</marin-app-info>
```

Do not include another About/Accessibility H2 or the standard Related information list in those templates; the shell supplies them. Optional `data-security-intro` and `data-updates-intro` templates add app-specific context without taking ownership of those sections. The header's `data-icon` template supplies the app icon.

The shell owns the header, menus, identity home link, footer, standard section containers, and skip link. Do not duplicate those IDs or hand-author replacement shell markup. The header holds only the app's own tabs; the footer includes About, Security, Accessibility, Tech, and Updates. Clicking the header identity follows `./`, reloading the default view rather than preserving in-memory workflow state.

Put app-specific JavaScript in `assets/app.js`. With both scripts deferred in the documented order, the shell's initial setup has completed before the application's `DOMContentLoaded` handler runs. Scope new styles to the app's workflow or a unique class prefix. Use the shell's existing tokens and components; do not override `.app-header`, `.app-footer`, `.marinos-banner`, or their internal layout in app CSS.

### Accessibility and loading

`scripts/check.sh` runs `vendor/marinos/audit-a11y.py`. It reads the app's files, so also check anything a script adds.

- **Headings go one level at a time.** The header draws the h1, so the first heading in the content is an `h2`. A card title takes the level the page needs; `h2` and `h3` card titles look the same in the shared grids.
- **Every form field has a name**, including a file input hidden with a class (add `aria-label`).
- **Keep the page in `main#main`**, including a sign-in or other screen that replaces it.
- **Status messages:** the shell adds a visually hidden `#app-status-message`, enough for screen reader announcements. If people need to read the messages, write the element yourself, first in `main`: `<div id="app-status-message" role="status" aria-live="polite"></div>`.
- **Do not move the page after it appears.** Keep a place for anything a script shows above other content. The shell keeps `main` at least a screen tall; a block that data fills, with more after it inside `main`, carries `data-loading` until it is filled or has failed (App Shell 2.12.0 and later).
- **Do not make controls wait for slow data.** Show them at once, mark what needs the data with a dash or "Loading {app name}…", and keep the error and retry screen.
- **Draw a long list a batch at a time** (100, then "Show more (100 of 1,455 left)"; `marin-ui/docs/components.md`, "Long lists: Show more"), and write a card's detail when it is opened. A card list under the page title has a visually hidden `h2` above it; `audit-a11y.py` lists one that does not.
- **Put the first items of large data in the page:** a page with thousands of items has the newest 100 written into its deployed HTML when it is built, drawn by one function shared by the page and the build, and replaces them when the full file arrives, holding filters and counts until then (`marin-ui/docs/components.md`, "Large data: the first items in the page").
- **Load a library when its feature is used,** and `defer` the ones the first screen needs. A script in the head with no `defer` blocks the page; `audit-a11y.py` (App Shell 2.12.3 and later) notes it.
- **Link style sheets from the HTML.** An `@import` is fetched only after the sheet that holds it.

Before release, run PageSpeed Insights on phone and desktop: layout shift below 0.1.

## Updating the shell

In a trusted local checkout of the reviewed `marin-app-shell` release, run:

```bash
bash scripts/install.sh /path/to/this-project
```

For the usual sibling-repository layout:

```bash
cd ../marin-app-shell
bash scripts/install.sh ../marin-app-template
cd ../marin-app-template
```

The installer copies the committed `dist/` release and replaces only `vendor/marinos/`. It does not update `marin.yml` or application HTML. Read the installed version:

```bash
python3 -c 'import json; print(json.load(open("vendor/marinos/manifest.json"))["shellVersion"])'
```

Set `platform.shell` in `marin.yml` to that exact version and update the current-version note in the README. Review release notes, run checks, and inspect the app before committing. Do not combine a shell release with independently updated Pico or Marin UI files. Shared defects belong upstream in the shell or design-system repository; consume the resulting shell release unchanged.

The installed manifest contains SHA-256 hashes and byte counts for the release files. The template checks validate those against the vendored bytes. They detect accidental changes, not publisher authenticity; use a trusted release source.

### Fonts and licenses

The shell's font paths resolve to the app's existing files:

```text
vendor/fonts/Jost-wght.ttf
vendor/fonts/open-sans/OpenSans-VariableFont_wdth,wght.woff2
```

Keep these assets and their existing license information. They are not copied into `vendor/marinos/` and are not overwritten by the shell installer. Shell and dependency notices are included under `vendor/marinos/licenses/`; see `THIRD_PARTY_NOTICES.md`.

## Adding a filter column (only if the app needs one)

The starter has no filter column, and most apps do not need one. Add it only when people search or filter a list of records. An app with no list to filter has no `filters.json`, no `.search-layout` and no sidebar, and does not add one to match other apps.

When the app does need one, never write the column by hand: no sidebar markup, no toggle, no search box, no Reset button, no filter groups, no placeholder. The shell draws all of it from a file:

1. Write `filters.json` next to the page. It follows `vendor/marinos/filter-panel.schema.json`: a search (optional), then groups of checkboxes (the default: people can combine choices), and, only where the choices exclude each other because something confines them (a time range, a year, a version), a radio choice or a drop-down, or a date range. Each group has a plural name and, when nothing is chosen, an "All …" text. Choices come from the app's own data (`options.from`), or the app hands them over after it loads them (`options: {"app": true}` and `setOptions`).
2. In the page, inside a `.search-layout`, put one empty `<div class="search-side" data-filter-column="filters.json" data-filter-name="things"></div>` beside a `.search-results` area.
3. In the app's script, listen for `marin-filter-change` (`detail.state`), filter the records, then call `setResults(count)` on the column. The column keeps the choices in the address, announces the count, offers Reset when nothing matches, and handles the keyboard, focus and narrow screens.
4. Run `bash scripts/check.sh`. It already runs `vendor/marinos/audit-filter-column.py --fail`, which lists a hand-written column and any `filters.json` that breaks the schema.

The full reference is "Filter column" in Marin UI's `docs/components.md` and in the shell's `docs/components.md`. `marin-jobs` (a live feed) and `marin-software` are the simplest working examples; `marin-mentions` (nested groups), `marin-reach` (a date range) and `marin-learn` (a page drawn from a template) show the rest.

## Adding steps (only if the whole app is a sequence of steps)

The starter has no steps, and most apps do not need them. Use the steps layout when the app's whole workflow is a sequence the person follows from the first step to the last (a guided process, a wizard). It needs App Shell 2.5.0 or later; install a newer shell first if `platform.shell` is older. A short flow inside one feature does not use it.

When the app does need it, never write the step list, the "Step 2 of 6" line, the "On this page" list or the step-switching script by hand. The shell does all of it from the markup:

1. In `#start`, put a `.search-layout` with the shell's collapsible column: a `button.filter-toggle` with `data-filter-toggle="steps"`, `data-filter-label="Steps"`, `aria-controls="steps-panel"` and `hidden`, then an `aside#steps-panel.search-sidebar` with `data-filter-column-exempt="steps"` that holds a `nav.steps[data-steps]` with an `ol` of links numbered in words ("1. Prepare"), one per step.
2. Beside it, a `.search-results` whose first child is `<div class="steps-progress" hidden></div>`, then `.steps-body` holding an empty `[data-steps-toc]` and `.steps-main`.
3. In `.steps-main`, one `section.step` per link, in the same order, with the link's id, an `h2`, a one-line intro, and one `.step-box` (with an `h3`) for each part (what to do, a field, an action, what comes next). Write no Previous or Next: the shell ends every step with them. Next is the one solid button with the next step's name in lowercase and an arrow ("Next: analyze"), Previous is a quiet icon-only button named "Previous: prepare", the first step has no Previous and the last has no Next, and both are at least 44 px, work with the keyboard and show a focus ring, in high contrast too.
4. Write no step code in `assets/app.js` or `assets/app.css`. The shell shows one step at a time, writes "Completed", "Current" or "Up next" under each step, marks the current one, fills the progress line and bar, builds "On this page" from the step's boxes, keeps the step in the address and moves focus to the step heading. By default, completed means earlier than the current step; the app saves nothing.
5. If a step needs real input, such as a file (a tool app like `marin-magic` or `marin-anonymizer`), let the app say when a step is completed (App Shell 2.19.0 or later). Put `data-steps-complete="app"` on the `nav`. Get the steps with `const steps = marinSteps(document.querySelector("nav[data-steps]"))` once the shell's script has run, call `steps.setComplete("upload")` when the input is there and `steps.setComplete("upload", false)` when the person clears it; looking ahead completes nothing. On a step that needs another, list what it needs (`data-step-needs="upload"`) and put an empty state right after its `h2`, in your own short words: what to do first, as a link to the step that gives it (`<p class="step-empty app-empty"><a href="#upload">Upload a file first</a></p>`). Until that step is completed, the shell shows only the heading, this message, and Previous and Next. After a file loads, open the next step with `steps.go("design")`; when a button that clears the input would hide itself, send the person back with `steps.go("upload")` so focus is never lost. A status line every step needs, such as file messages, goes above `.steps-body`, not inside one step.
6. Add `python3 vendor/marinos/audit-steps.py . --fail` to `scripts/check.sh` (it lists a hand-written step list, Previous or Next buttons, current-step code, and a step with `data-step-needs` that has no `.step-empty` message or needs a step that does not exist), then run `bash scripts/check.sh --browser`. The step list is exempt from `audit-filter-column.py` through `data-filter-column-exempt="steps"`. On a narrow screen the shell closes the open list when a step is chosen.

The full markup is "Steps layout" in Marin UI's `docs/components.md`. `marin-spec` is the working example of a guided process, and `marin-magic` of steps the app marks itself.

## Home page (only if the app's home page is a list of things)

The starter's `<main id="main" class="container app-main">` is already the page every app's home page uses (32px above, 16px at the sides, 72px below). An app whose home page lists what it holds (a directory of apps, the collections of Docs or Pulse) keeps it and adds, in this order:

1. A `<search class="home-search" hidden>` first: the shell's `.search-input-field`, a `.mm-results-summary` with the status line, and a `.home-search__results` that groups results by kind in `.home-search__group`. It stays `hidden` until JavaScript runs.
2. The cards in `<div class="directory-grid">`, each an `<article class="app-card directory-card">` (a status badge goes in `.directory-card__badges`). Never type the cards into the page: list them in `home.json` (checked against `vendor/marinos/home.schema.json`), put `<!-- BEGIN generated home: python3 vendor/marinos/build-home.py . -->` and `<!-- END generated home -->` inside the grid, and run `python3 vendor/marinos/build-home.py .` to write them. `scripts/check.sh` already runs it with `--check` (App Shell 2.17.0 and later).

All of it comes from the shell (App Shell 2.10.0 and later), so write none of this CSS in `assets/app.css`, and do not use `docs-main` or `page` for the home page: those are for a document and sit 8px off from every other app's home page. The full markup is "Home page" in Marin UI's `docs/components.md`. `marin-pulse` is the working example.

## Cards

Every card is an `.app-card` (the one variant is `.app-card--secondary`). Never set a card's border, radius, background or shadow in the app's CSS; a card whose colors change with a state sets `--app-card-bg`, `--app-card-border` and `--app-card-shadow` on itself (App Shell 2.8.0 and later), and a card that holds one main thing may set more padding on a class of its own. A list of cards is `.search-results-list`; a record card is an `.app-card.mm-card` with the shared parts (`.mm-card__select`, `__image`, `__body`, `__title`, `__byline`, `__meta`, `__text`). The shell supplies all of them, at one set of sizes in every app, so do not copy their rules into `assets/app.css`. Text for reading is a plain bordered box, not a card. `scripts/check.sh` runs `vendor/marinos/audit-cards.py --fail` (App Shell 2.7.0 and later), which lists a copy of these rules or a redrawn card surface. See "Cards" in Marin UI's `docs/components.md`.

## Adding documents in a set, or search that reads text (only if the app needs them)

The starter has neither, and most apps do not need them. Add them only when the app holds documents that belong together (the pages of a guide, the regulations of a manual, a collection of procedures), or when people search the text of documents. An app without these does not add them to match other apps.

When the app does need them, do not design the navigation or the results. Follow the standards in Marin UI's `docs/components.md` and copy `marin-docs`, which is the reference:

- **"Document set outline":** one left navigation for every document in a set (the set, its groups, its documents, the current one marked, a search box under the title) and a previous and next link at the foot of each document. Build both from the data the set already has, with one function, as plain HTML. Do not write the navigation by hand into a page. Reference: `marin-docs/scripts/doc-nav.js` and `doc-pager.js`.
- **"Document set landing page":** the list page of the set is one card for each group, listing its documents as links, with a search box above that looks through the whole set. Only what the data holds; no written summaries. Reference: `marin-docs/pmrs/`.
- **"Search results that show where the words are":** a search of document text shows a line of the text under each result with the matched words marked, and marks the same words on the page that opens. The text is in one file for each set, read only after a person starts to search. Reference: `marin-docs/home-search.js`, `doc-search.js` and `doc-highlight.js`.
- **"Document set glossary":** a set that defines terms has one glossary page for the set, built from its `DefinedTerm` data, A to Z, each term linked to the section that defines it, in a "Reference" group of the left navigation. Not one list shared across sets. Reference: `marin-docs/pmrs/glossary.html`.
- **"Citing a document":** a document people quote has Citation in its Copy menu and, beside each numbered section's heading, `<marin-actions context="section">` (Copy with Citation, Share) scoped to that section. Every copy and download function is an item in the Copy or Download menu, never a separate button. Built by the generator and handled by one shared script. Reference: `marin-docs/guides/guide-actions.js`.
- A document left off the lists is left off the navigation, the cards and every search file.

Every page has its action buttons directly below its title: `<marin-actions context="page">` (App Shell 2.21.0; "Action buttons" in the shell's `docs/components.md`). Do not build a Copy, Download, Share, Bookmark, Print, RSS or Expand button by hand; `audit-actions.py` in `scripts/check.sh` lists one.

When the app adds these, also take the pages below the home page into the shell (header, footer, no breadcrumb), as `marin-docs` and `marin-budget` do: each sets `data-app-root` on `<body>` (`../` one folder down), so the app name links home, and `title-heading="false"` on its header when it has its own title.

## Test changes

Run the local, dependency-light checks:

```bash
bash scripts/check.sh
```

Python 3 is required. These checks validate the generated security-meta block and run its offline regression tests, then check the manifest hashes and version pin, component structure, asset order, local assets, metadata syntax within the simple platform block, and removal of the legacy runtime. JavaScript syntax is checked when Node is available; the command explicitly reports when that check is skipped. These checks do not build or modify the vendored release. They also run `vendor/marinos/audit-buttons.py` (it ships with the shell), which fails when a button does not follow the Marin button standard (see `marin-digital-standards/product-design/interaction-design.md`). Build a button as `.action-button` (add `data-icon="name"` for an icon, with `aria-label` and `title`), or `.primary` for the one main action of a screen. Mark content that is a button (a calendar event) with `data-button-kind="content"`.

For browser integration checks, install the packages in `tests/requirements.txt` (`python3 -m pip install -r tests/requirements.txt`, then `python3 -m playwright install chromium`), then run:

```bash
bash scripts/check.sh --browser
```

On GitHub, `.github/workflows/check.yml` runs this in Playwright's container image, which already has Chromium and its system packages. Its tag must match the `playwright` pin in `tests/requirements.txt`; never use `playwright install --with-deps` in a workflow. This option fails rather than silently skipping when its browser dependencies are missing. The browser test uses the real page and assets over localhost under a project-site subpath. External catalog and GitHub responses are fixtures, so the test makes no live external requests and does not verify external service availability. Security JSON is served from this app. Test coverage includes sections, default and direct hash routes, browser history, identity-to-home navigation, keyboard focus, mobile menus, narrow layouts, color modes, and the JavaScript-disabled message. A separate browser security test uses the shipped policy to allow the configured feeds/data images while denying unapproved connections, external scripts, inline scripts/event handlers, and inline style elements. It also checks that cross-origin Referer requests do not expose the app path/query. Expected CSP violations in these intentional negative probes are not normal app failures.

To save optional review screenshots outside the repo:

```bash
python3 tests/browser_smoke.py --screenshots /tmp/marin-template-review
```

For browser environments that block URL navigation, a reduced, in-memory component test is also available:

```bash
python3 tests/browser_smoke.py --in-memory
```

This mode renders the same source HTML, CSS, JavaScript, and local fonts in memory with fixture fetch responses. It tests component rendering, route handling, menus, keyboard behavior, and layout. It does **not** test HTTP resource loading, deferred-script loading timing, or actually following the home link; its output reports those omissions. Use the full HTTP test or manual local-browser review before merging.

Add regression tests for the real workflow as you build an app. This starter has no business logic to exercise. Automated smoke tests are not an accessibility-conformance audit: manually review keyboard use, screen-reader behavior, 200% zoom/reflow, contrast, and the app's primary task. Run the County's accessibility review tools, including WAVE, over HTTP.

## Security setup

`security.json` is the source of truth for the app's configured policy. The marked block immediately after the charset declaration in `index.html` contains two static tags:

- `<meta http-equiv="Content-Security-Policy" ...>` enforces the configured CSP.
- `<meta name="referrer" content="strict-origin-when-cross-origin">` sets the document's referrer policy.

Keep both before the favicon, stylesheet links, scripts, preloads, or other resource-loading elements. Do not generate security meta tags at runtime or attempt to enforce a policy merely by fetching JSON.

After a reviewed configuration change, regenerate the block and check the result:

```bash
python3 scripts/sync-security-meta.py --write
python3 scripts/sync-security-meta.py --check
bash scripts/check.sh
```

The emitter uses Python's standard library, makes no network requests, and edits only the marked block. It defaults to read-only checking. The generated HTML is committed, so deployment and normal local use need no build step. `bash scripts/check.sh` checks synchronization; it does not silently fix it. This emitter checks a supported directive/token format and placement, not the full MarinOS schema or every browser's CSP grammar.

### Starter-specific allowances

The supplied internal profile has been adjusted explicitly for the enabled shell features:

```text
connect-src 'self' https://marincountygov.github.io/marin-os/catalog.json https://marincountygov.github.io/marin-os/data/lighthouse.json https://marincountygov.github.io/marin-os/data/tech.json https://api.github.com
img-src 'self' data:
```

The three MarinOS URLs are path-scoped rather than allowing every resource on that external origin: the catalog feeds the banner menu, `lighthouse.json` feeds the Accessibility section's score, and `tech.json` feeds the Tech section. Without the last two, those sections show "couldn't load" on the deployed app. The GitHub API origin supports the configurable repository used by Updates. Same-origin requests cover the app's `security.json`. `data:` is allowed for images only, supporting the current SVG favicon and Pico's embedded control icons. The external feeds are also recorded in `data.externalDataSources`. These are request destinations, not permission for external JavaScript.

`default-src`, `script-src`, `style-src`, and `font-src` remain `'self'`. The starter adds neither `'unsafe-inline'`, `'unsafe-eval'`, nor wildcard origins. Objects remain blocked, while base URLs and form targets remain same-origin. Narrow the allowed destinations when removing shell features; review and declare additional destinations when adding app features. Do not fix a blocked resource by broadly allowing all origins or inline scripts.

### Limits and review

Meta-delivered CSP cannot enforce `frame-ancestors`, `sandbox`, or `report-uri`, and there is no meta-delivered report-only CSP. The emitter rejects those directives instead of silently claiming enforcement; unsupported directives such as `report-to` also require a separate design review before extending this small emitter. Do not add fake `http-equiv` tags for X-Frame-Options, X-Content-Type-Options, Permissions-Policy, or HSTS. The existing header-only exceptions in `security.json` remain in place. This task does not configure server headers, HTTPS redirects, authentication, or GitHub scanning features.

Reporting contacts, exception owners, review dates, and security.txt expiry are preserved. Replace `APP_OWNER` and update review dates only following an actual review. The starter's internal profile and other advertised controls must still be checked against the real application and hosting setup.

For environments that cannot navigate a browser to localhost, these limited fixtures can run separately:

```bash
python3 tests/browser_smoke.py --in-memory
python3 tests/browser_security.py --in-memory
```

The first deliberately removes CSP from its in-memory document to inject component-test scripts/styles; it is not a security test. The second keeps the exact shipped meta tags and tests real browser CSP decisions against intercepted fixture responses. Its opaque-origin document cannot verify same-origin assets or Referer header delivery. Neither fixture substitutes for `bash scripts/check.sh --browser` and a real browser review of the deployed app. No test requires live GitHub/catalog access.

When an app is served from `localhost`, the shell reads the Accessibility score and Tech data from a local MarinOS server at `http://localhost:8935` instead of the deployed MarinOS. The app's CSP blocks that origin on purpose, so the console shows a blocked request and the sections say they couldn't load. This is expected during local development; the browser tests ignore it. Use the deployed app to check those sections.

Reference behavior: [CSP meta delivery](https://www.w3.org/TR/CSP3/#meta-element) and [referrer-policy meta delivery](https://www.w3.org/TR/referrer-policy/#referrer-policy-delivery-meta).

Keep `.nojekyll` so the existing branch-based Pages setup can publish `.well-known/security.txt`. Preserve reporting contacts unless an authorized owner changes them.

## Template maintenance and downstream tooling

`TEMPLATE_VERSION` is the starter's release/provenance marker; `platform.shell` is the ongoing runtime dependency. Version 2.0.0 changes the starter's structure from copied shell markup to component hosts. Do not use future template versions as an app-upgrade mechanism.

For agents working on this template, see `AGENTS.md`. Creating an app should also replace those instructions with app-specific guidance. The `marin-skills/marin-app-builder` workflow and any old template migration scripts need a separate review for this structure; this patch does not modify sibling repositories.

## Deployment

`marin.yml` currently names GitHub Pages. Confirm the app's actual Pages source and hosting configuration, then document its deployment procedure here. The starter's only workflow is `.github/workflows/check.yml`, which runs the checks; it does not deploy.

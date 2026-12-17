# Development

Run and check commands are in the [README](../README.md). Browser tests need Python Playwright (`tests/requirements.txt`) and Chromium. Node is optional; without it the JavaScript syntax check is skipped.

## How it is put together

| File | Does |
|---|---|
| `index.html`, `assets/app.js`, `home.json` | The home page and its cards |
| `vendors.html`, `assets/vendors.js` | The vendor list, and each vendor's page (`vendors.html?vendor=V001`) |
| `assets/data.js` | Loads the data for the list and vendor pages, and shows the offline and error states |
| `filters.json` | The filter column the shell draws |
| `data/vendors.json` | Made-up vendor data |
| `assets/gate.js` | Password screen |
| `sw.js`, `manifest.webmanifest`, `pwa/` | Install and offline copy, written by the App Shell from `pwa:` in `marin.yml` |
| `catalog-entry.json` | The app's catalog entry; the shell draws the home-screen icons from it |
| `scripts/check-data.py` | Refuses data that could be real |

## Adding a tool

Add a card to `home.json`, run `python3 vendor/marinos/build-home.py .`, then give the new page what `AGENTS.md` lists.

## Offline use

The App Shell gives the app install, offline use and updates (`pwa: { install: true, offline: full }` in `marin.yml`). Its `sw.js` saves the app's own files and the vendor data on the device. The network comes first. The saved copy shows when there is no connection, the server returns an error, or nothing answers within 5 seconds, however old the copy is. A page opened from the saved copy gets the rest of its files from it at once, and only its vendor data tries the network first. Requests to other sites are left alone. Cache names start with `marin-emergency:`.

The password is asked again after the app is fully closed: `assets/gate.js` keeps it only for the tab or app window.

`audit-pwa.py` fails when a page loads a file `sw.js` does not list; install the shell again to fix it. In `check.sh --browser`, the shell's `browser-pwa.py` tests install, offline, a server error, a slow connection and updates, past the password screen (`tests/unlock.js`). `tests/browser_offline.py` tests what is Emergency's own: the password offline, saved vendor data and its filters, newer data when the connection returns, and the no-saved-data message.

A browser can delete saved copies itself. The copy can be read on the device without the password.

## Security

`security.json` holds the policy. After a reviewed change, run `python3 scripts/sync-security-meta.py --write`; it writes the same meta tags into every page. GitHub Pages cannot send custom headers, so the gaps in `security.json` stay recorded as exceptions.

No full security review has been recorded. Do one before any real data.

## Updating the shell

From the folder that holds the `marin-*` repositories:

```bash
bash marin-app-shell/scripts/install.sh marin-emergency
```

The installer copies the committed `dist/` release and replaces only `vendor/marinos/`. It does not update `marin.yml` or application HTML. Read the installed version:

```bash
python3 -c 'import json; print(json.load(open("vendor/marinos/manifest.json"))["shellVersion"])'
```

Set `platform.shell` in `marin.yml` to that exact version. Review release notes, run checks, and inspect the app before committing. Do not combine a shell release with independently updated Pico or Marin UI files. Shared defects belong upstream in the shell or design-system repository; consume the resulting shell release unchanged.

The installed manifest contains SHA-256 hashes and byte counts for the release files. The checks validate those against the vendored bytes. They detect accidental changes, not publisher authenticity; use a trusted release source.

### Fonts and licenses

The shell's font paths resolve to the app's existing files:

```text
vendor/fonts/Jost-wght.ttf
vendor/fonts/open-sans/OpenSans-VariableFont_wdth,wght.woff2
```

Keep these assets and their existing license information. They are not copied into `vendor/marinos/` and are not overwritten by the shell installer. Shell and dependency notices are included under `vendor/marinos/licenses/`; see `THIRD_PARTY_NOTICES.md`.

## Browser tests without localhost

For environments that cannot navigate a browser to localhost, these limited fixtures can run separately:

```bash
python3 tests/browser_smoke.py --in-memory
python3 tests/browser_security.py --in-memory
```

The first deliberately removes CSP from its in-memory document to inject component-test scripts/styles; it is not a security test. The second keeps the exact shipped meta tags and tests real browser CSP decisions against intercepted fixture responses. Its opaque-origin document cannot verify same-origin assets or Referer header delivery. Neither fixture substitutes for `bash scripts/check.sh --browser` and a real browser review of the deployed app. No test requires live GitHub/catalog access.

When an app is served from `localhost`, the shell reads the Accessibility score and Tech data from marin-data's local server at `http://localhost:8050/data/` instead of the published data address. The app's CSP blocks that origin on purpose, so the console shows a blocked request and the sections say they couldn't load. This is expected during local development; the browser tests ignore it. Use the deployed app to check those sections.

Reference behavior: [CSP meta delivery](https://www.w3.org/TR/CSP3/#meta-element) and [referrer-policy meta delivery](https://www.w3.org/TR/referrer-policy/#referrer-policy-delivery-meta).

Keep `.nojekyll` so the existing branch-based Pages setup can publish `.well-known/security.txt`. Preserve reporting contacts unless an authorized owner changes them.

## Deployment

GitHub Pages publishes the root of `main` to https://marincountygov.github.io/marin-emergency/. Merging to `main` publishes. `.github/workflows/check.yml` runs the checks but does not stop a publish, so merge only after they pass.

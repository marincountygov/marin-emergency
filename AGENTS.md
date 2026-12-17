# Working on Marin Emergency

Read [SPEC.md](SPEC.md) first. If the work shows the spec is wrong, update it and get the owner's approval.

## Rules

- Made-up data only. No real vendor, person, email, phone, contract or money value, in data, tests or docs.
- Never commit anything in `discovery/` except its `README.md`.
- The password screen is not access control. Do not describe it as security.
- Do not edit `vendor/marinos/`. Fix shared problems in `marin-ui` or `marin-app-shell`.
- `sw.js`, `manifest.webmanifest` and `pwa/` come from the App Shell (`pwa:` in `marin.yml`). Never edit them. When a page starts loading a new file, install the shell again so `sw.js` lists it; `audit-pwa.py` fails until then.
- A new page needs `assets/gate.js` first, the security meta block and its name in `PAGES` in `scripts/sync-security-meta.py`.

- Home page cards come from `home.json`. Never edit them in `index.html`.

## Outside code

Do not add a library, package, font, GitHub Action, container, outside script or copied code on your own. This goes for people and tools, tests included.

1. Try without it: the browser, Node or Python, the App Shell, Marin UI, or something already on `marin-digital-standards/security/approved-dependencies.json`.
2. If that does not work, stop. Fill in the request form in `marin-digital-standards/security/dependencies.md` and give it to the platform owner.
3. Add it only after the list has it, at the exact version listed.

`.github/workflows/shared-checks.yml` checks every pull request against the list. Never change that file, or hide a file from the check, to make it pass.

## Before finishing

Run `bash scripts/check.sh --browser`. Check keyboard use, narrow screens, and light and dark.

## Copied from other apps

Start a change from the same source.

- Password screen (`assets/gate.js` and its styles): Marin Budget, `shared/gate.js`.
- Filter column and card list: Marin Software and the shell's filter column.
- Sort and action buttons in one toolbar: Marin Mentions.
- Cards and a vendor's page (`assets/vendors.js`): Marin Jobs. The shell draws both.
- Home page cards: Marin Pulse.
- Install and offline use: the App Shell (`pwa:` in `marin.yml`). Marin Meeting Meter uses it the same way.

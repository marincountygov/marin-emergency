# Working on Marin Emergency

Read [SPEC.md](SPEC.md) first. If the work shows the spec is wrong, update it and get the owner's approval.

## Rules

- Made-up data only. No real vendor, person, email, phone, contract or money value, in data, tests or docs.
- Never commit anything in `discovery/` except its `README.md`.
- The password screen is not access control. Do not describe it as security.
- Do not edit `vendor/marinos/`. Fix shared problems in `marin-ui` or `marin-app-shell`.
- When the page starts loading a new file, add it to `FILES` in `sw.js`.
- A new page needs `assets/gate.js` first, the security meta block and its name in `PAGES` in `scripts/sync-security-meta.py`.

- Home page cards come from `home.json`. Never edit them in `index.html`.

## Before finishing

Run `bash scripts/check.sh --browser`. Check keyboard use, narrow screens, and light and dark.

## Copied from other apps

Start a change from the same source.

- Password screen (`assets/gate.js` and its styles): Marin Budget, `shared/gate.js`.
- Line above the results (`assets/results-line.js` and its styles): Marin Census.
- Filter column and card list: Marin Software and the shell's filter column.
- Sort and action buttons in one toolbar: Marin Mentions.
- A vendor's page and its facts box (`vendor.html`, `.facts`): Marin Budget's contract page.
- Home page cards: Marin Pulse.
- Offline use (`sw.js`): new here; no other app has it yet.

# Build plan: Marin Emergency vendor lookup

Status: Approved (2026-12-07), stage 6

Builds the demonstration described in [SPEC.md](../SPEC.md). One step per session. Mark a step done when its checks pass.

## Already done

- Password screen (REQ-030; AC-034). Offline use of it (AC-035) is checked in step 4.
- App name, description and security settings.
- Icon: Lucide `heart-handshake` in the header and favicon.

## Decisions for the build

- The home page is a set of cards. The vendor lookup has its own page.
- Follow `marin-skills/marin-app-builder`, "Data-browsing apps". Read `marin-mentions` source before writing the list, and copy it.
- The filter column comes from `filters.json` and the shell: Search, then a "Categories" checkbox group, A to Z. (Settles OQ-07.)
- One card for each vendor, with all its categories and contacts. (Settles OQ-08.)
- Data lives in one file, `data/vendors.json`, using Schema.org `Organization` and `ContactPoint`.
- No build step and no new library.

## Changes after step 4

- The home page is a set of cards from `home.json`. The vendor lookup is on `vendors.html` (REQ-032, AC-037). This replaces the earlier "lookup is the home page" decision.
- Removed the purchasing authority line (REQ-019, AC-020 retired).
- A card opens the vendor's own page (`vendor.html`), which holds the contacts (REQ-031, AC-036). Cards stay without contacts.
- The list's action buttons sit with Sort above the results. A category on a vendor's page opens the filtered list.

## Steps

### 1. Made-up data and its check (done)

- Add `data/vendors.json`: about 20 made-up vendors across the 10 categories, with a last-updated date and time. Include a vendor with several contacts, one with two categories and a contact with no phone.
- Add `scripts/check-data.py`: required fields, known categories, emails at `example.com`, phones from 555-0100 to 555-0199, no money fields. Run it from `scripts/check.sh`.
- Say in the README how to update the data: edit, run the checks, merge only when they pass.
- Do not copy names, emails or ID numbers from `discovery/`.
- **Covers:** REQ-004, 008, 022, 023, 025, 026. AC-023, 024, 029, 030.
- **Check:** `bash scripts/check.sh` passes. A test file with a missing field, and one with a real-looking email, both fail and name the problem. The pull request check runs the same script.

### 2. Vendor list and category filter (done)

- Replace the starter section with the filter column, count line, sort (A to Z, Z to A) and vendor cards.
- Show the last-updated date and time, the demonstration notice and the purchasing authority line. Use the wording in section 9 of the spec.
- Show "Loading Marin Emergency…" and the no-results message.
- Update the About and Accessibility text.
- **Covers:** REQ-002, 005, 006, 009, 010, 015, 016, 018, 019, 020, 027. AC-002, 004, 005, 006, 010, 011, 016, 017, 019, 020, 021, 031.
- **Check:** browser tests for filtering, search, no results and a 360-pixel screen.

### 3. Call and email (done)

- Make each phone number and email address a link, styled by the shell's link rules.
- Show "Phone number not available" or "Email address not available" with no action.
- **Covers:** REQ-007, 021. AC-007, 008, 022.
- **Check:** browser tests on link addresses and missing values. Try both on a phone.

### 4. Offline use (done)

No MarinOS app works offline yet, so this is new. Keep it small.

- Add `sw.js`: save the app's own files and data. Try the network first, then the saved copy. Never expire by age.
- Name saved copies with a `marin-emergency` prefix, because MarinOS apps share one web address. Leave other sites' requests alone.
- Show the offline message with the last update, and the no-saved-data message.
- Refresh the data when the connection returns.
- Update `security.json` and the README to say what is saved on the device.
- **Covers:** REQ-009, 011, 012, 013, 014, 029. AC-009, 010, 012, 013, 014, 015, 033, 035.
- **Check:** browser tests that load, go offline, reload, enter the password, reconnect and pick up changed data. Move the clock ahead 30 days.

### 5. Accessibility and device review (in progress)

Done on 2026-12-07: automated checks of keyboard order and focus, contrast in light and dark, 320-pixel reflow, the accessibility tree and a security check of the app's own code. Fixed: long emails scrolled sideways, and the offline message might not be read aloud.

Still open: screen reader, 200% browser zoom by hand, County phones and tablets, and Safari.

- Run `marin-skills/accessibility-review`.
- Check keyboard, screen reader, 200% text, light and dark, and typical County phones and tablets.
- Run the security review for the password screen, offline copy and data file.
- **Covers:** REQ-024. AC-025 to 028.
- **Check:** applicable WCAG 2.2 AA criteria pass. The owner tries it on a County device.

### 6. Launch (in progress)

Done on 2026-12-07: GitHub Pages is on, the live app was tested, and the starter docs were replaced.

Shared updates made on 2026-12-07: the offline pattern, the `heart-handshake` and `store` icons and the long-email fix are in `marin-ui` 1.58.0, and the builder skill points to the offline pattern.

Still open: delete this plan after step 5. When a shell release includes `marin-ui` 1.58.0, install it and remove the app's own `.link-context-nowrap` rule in `assets/app.css`.

- The owner turns on GitHub Pages. Check the shared link opens the app.
- Replace the template text in `README.md`, `AGENTS.md`, `CHANGELOG.md` and `docs/development.md`.
- List the app in the MarinOS catalog only if the owner asks.
- Delete this plan.
- **Covers:** REQ-001. AC-001.
- **Check:** every acceptance criterion in the spec passes, except the deferred ones.

## Not built

REQ-003, 017 and 028 (AC-003, 018, 032) are deferred. Real data, individual sign-in and secure hosting wait for the open questions in section 16 of the spec.

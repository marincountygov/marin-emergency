# Project brief: Marin Emergency

## Project

Emergency tools for County staff. The first tool is a phone-friendly vendor lookup, starting as a demonstration with made-up data. More tools will come later.

## Problem

Field staff need supplies and services quickly during an emergency. They need an easy way to find which vendors are approved and how to reach them.

## Why this matters

- Confirmed: Finance and Administration asked for better access to approved vendor and contract information.
- Confirmed: Field staff face delays finding supplies and services.
- Inferred: Easier access could save time and effort during a response.

## Users

- Public Works field staff, with Fire and Parks expected.
- Authorized purchasing staff.
- Emergency Operations Center staff in Operations, Logistics, and Finance and Administration.

## Experience

A staff member opens a link on a County phone or tablet, enters a password, picks a service category and sees matching vendors. Each vendor has a page with contact details, and they can call or email from it. The app shows when the information was last updated and keeps working without a connection. Purchases follow existing procedures outside the app.

## Scope

- Shared password login screen.
- Search by service category.
- Vendor names and contacts, all made up.
- Tap to call or email.
- Last-updated date and time.
- Offline use.
- Data updated by hand.

## Not included

- Real vendor, contact or contract data.
- A Logistics view with dollar amounts.
- An upload page.
- Purchases, invoices or resource requests.
- Public use.
- Individual sign-in.

## Key decisions

| Decision | Status |
|---|---|
| The app is named Marin Emergency. | Confirmed |
| This build is a field demonstration with made-up data. | Confirmed |
| Service categories are real. | Confirmed |
| Every made-up vendor counts as approved with an active contract. | Confirmed |
| A shared password screen opens the app. | Confirmed |
| The Logistics view comes later. | Confirmed |
| Data is updated by hand. | Confirmed |
| Only authorized staff may purchase or send vendors to a site. | Confirmed |
| Saved information does not expire because of age. | Confirmed |

## Deadlines

Confirmed: The work is urgent because of current emergency preparation. No launch date is set.

## Key risks and mitigation

| Risk | Status | Mitigation |
|---|---|---|
| Real contact details become public. | Confirmed | Use made-up data only and keep real files out of the repository. |
| The password screen is mistaken for real security. | Inferred | Say plainly that it is not, and add real sign-in before any real data. |
| Someone treats demonstration vendors as real. | Inferred | Show a demonstration notice and use clearly made-up names. |
| Saved information goes out of date offline. | Inferred | Show the last update and refresh when connected. |

## Open questions

These matter before any use with real data:

- Which vendors and contracts may be shown, and from which fields?
- Who may approve sharing real data?
- Where will it be hosted, and how will staff sign in?
- Who sees contact details, and how long are they kept?
- Who updates the data and owns the app long term?
- How will success be measured?

## Success

- Confirmed: Staff can open the link, find a vendor and get the contact details they need.
- Confirmed: Information is current when connected and still available offline.
- Recommended: Measure time to find a vendor, accuracy and staff feedback.

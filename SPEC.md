# SPEC: Marin Emergency

Every item is marked Confirmed, Inferred, Recommended or Open question. Source codes are listed in section 17.

## 1. Summary

- **Project name:** Marin Emergency (Confirmed, S3)
- **Problem:** Field staff do not have a handy way to find approved vendors and active contracts during an emergency. (Confirmed, S1)
- **Users:** Field, purchasing and Emergency Operations Center (EOC) staff. (Confirmed, S1, S2)
- **Desired outcome:** Staff find and contact the right vendor quickly. (Confirmed, S1, S2)
- **Project owner:** EOC Finance and Administration Section, as the requesting team. (Confirmed, S1) The long-term owner is an Open question (OQ-22).
- **Who tests it (UAT):** EOC Finance and Administration Section. (Confirmed, S1) Parks field staff are proposed testers. (Confirmed as proposed, S1)
- **Other stakeholders:** Public Works, Fire, Parks, EOC Operations and Logistics Sections, and Information Services and Technology. (Confirmed, S1)
- **Specification status:** Draft

**Scope over time:** The app will hold more emergency functions later. The vendor lookup is the first. (Confirmed, S3) This spec covers only the vendor lookup.

**This build:** a demonstration of the field lookup that uses made-up data only. (Confirmed, S3) Real data, individual sign-in and secure hosting come later.

## 2. Platform and delivery

- **Audience:** Staff (Confirmed, S1, S2)
- **Security profile:** internal (Recommended, S4: the profile for staff apps)
- **Delivery:** A mobile-friendly web app opened by a link on County phones and tablets. (Confirmed, S1, S2)
- **Hosting:** GitHub Pages from a public repository for the demonstration. (Inferred, S1) Hosting for real data is an Open question (OQ-15).
- **Login screen:** One shared password, checked in the browser. (Confirmed, S3) It keeps casual visitors out. It is not access control.

## 3. Goals

- Give field staff quick access to approved vendors and their contacts. (Confirmed, S1)
- Keep the information usable with a poor or missing connection. (Confirmed, S1, S2)
- Show when the information was last updated. (Confirmed, S1)
- Keep Finance and Administration's current spreadsheet as the record for real data. (Confirmed, S1)
- Reduce the time it takes to find a vendor. (Inferred)

## 4. Non-goals

This build does not include:

- Real vendor, contact or contract data. (Confirmed, S3)
- A Logistics view with contract values or spending limits. (Confirmed, S3)
- An upload page for updating data. (Confirmed, S3)
- Dollar amounts of any kind in the field view. (Confirmed, S2)
- Purchases, invoices or resource requests. (Confirmed, S1)
- Tracking vendor calls or messages. (Confirmed, S1)
- Public use. (Confirmed, S1)
- Individual accounts or secure sign-in. (Confirmed, S3)

The app also does not replace County finance or resource request systems, add vendors, write contracts, grant purchasing authority or track vendor stock. (Inferred)

## 5. Users

- **Field staff** (Public Works first; Fire and Parks expected): search on a phone, contact vendors, work offline. (Confirmed, S1, S2)
- **Authorized purchasing staff:** find approved vendors to start purchases within their existing authority. (Confirmed, S2)
- **EOC Operations and Logistics staff:** find vendors to support resource requests and sourcing. (Confirmed, S1)
- **Finance and Administration staff:** keep the source data. (Confirmed, S1)
- **Data updater:** changes the app's data file. (Inferred) Who does this for real data is an Open question (OQ-04).

## 6. User stories

- **US-001** (Confirmed, S1): As a field staff member, I would like to search approved vendors by service category on my phone in order to find emergency resources quickly.
- **US-002** (Confirmed, S2): As an authorized purchasing staff member, I would like to see approved vendors with active contracts in order to start purchases within my existing authority.
- **US-003** (Confirmed, S1): As an Operations Section staff member, I would like to see approved vendor information in order to support resource requests.
- **US-004** (Deferred, S3): As a Logistics Section staff member, I would like to see vendor and contract information, including money details, in order to support sourcing.
- **US-005** (Confirmed, S1): As a Finance and Administration staff member, I would like the app to follow our contract tracking information in order to share vetted vendors without changing how we maintain them.
- **US-006** (Inferred): As the data updater, I would like to change the app's vendor data when the source changes in order to keep it current.
- **US-007** (Confirmed, S1, S2): As a field staff member with a poor connection, I would like to see vendor information offline in order to keep working.

## 7. Workflows

- **WF-001, update data** (Confirmed, S3): The updater edits the data file. A check validates it. The updater publishes it with a new last-updated date.
- **WF-002, find a vendor** (Confirmed, S1, S2): Open the link, enter the password, choose Vendors, pick a service category, open a vendor, then call or email outside the app. Only authorized staff start purchases or send vendors to a site, using existing procedures.
- **WF-003, work offline** (Confirmed, S1, S2): Open information saved earlier. The app says it is offline. It refreshes when the connection returns.
- **WF-004, Logistics view:** Deferred (S3).
- **WF-005, resource requests** (Confirmed, S1): Requests, purchases and invoices stay in existing systems.

## 8. Requirements

Priorities are Recommended: P1 must have, P2 should have, P3 can wait.

| ID | Requirement | Priority | Evidence | Stories | Criteria |
|---|---|---|---|---|---|
| REQ-001 | A shareable link opens the field lookup | P1 | Confirmed, S1, S2 | US-001, 002, 003, 007 | AC-001 |
| REQ-002 | Works well on phones and tablets | P1 | Confirmed, S1 | US-001, 002, 007 | AC-002 |
| REQ-003 | Use the existing contract spreadsheet as the source for real data | Deferred | Confirmed, S1 | US-005 | AC-003 |
| REQ-004 | Show only approved vendors with active contracts. In this build, every made-up vendor counts as approved and active | P1 | Confirmed, S1, S3 | US-001, 002, 003, 005 | AC-004 |
| REQ-005 | Search by service category | P1 | Confirmed, S1 | US-001, 002, 003 | AC-005 |
| REQ-006 | Show vendor name, category and contacts | P1 | Confirmed, S1 | US-001, 002, 003 | AC-006 |
| REQ-007 | Tap to call or email when available | P2 | Recommended | US-001, 002 | AC-007, 008 |
| REQ-008 | Update the data file by hand | P1 | Confirmed, S2, S3 | US-005, 006 | AC-009 |
| REQ-009 | Connected users get the latest published data. For real data it must be current as of that day | P1 | Confirmed, S2 | US-001, 002, 005, 006 | AC-010 |
| REQ-010 | Show the last-updated date and time | P1 | Confirmed, S1 | US-001, 005, 006, 007 | AC-011 |
| REQ-011 | Saved information stays available offline | P1 | Confirmed, S1, S2 | US-007 | AC-012 |
| REQ-012 | Saved information does not expire because of age | P1 | Confirmed, S2 | US-007 | AC-013 |
| REQ-013 | Say when the app is offline | P2 | Recommended | US-001, 007 | AC-014 |
| REQ-014 | Get newer data when the connection returns | P2 | Recommended | US-006, 007 | AC-015 |
| REQ-015 | The field lookup is read-only | P1 | Confirmed, S1 | US-001, 005 | AC-016 |
| REQ-016 | Show no contract values or spending limits | P1 | Confirmed, S2 | US-001, 002 | AC-017 |
| REQ-017 | Logistics view with money details | Deferred | Confirmed, S3 | US-004 | AC-018 |
| REQ-018 | Support authorized purchasing without granting authority or processing transactions | P1 | Confirmed, S1, S2 | US-002 | AC-019 |
| REQ-019 | Explain who may purchase | Retired | Removed by the owner, S3 | US-001, 002, 003 | AC-020 |
| REQ-020 | Say when no vendor matches | P2 | Recommended | US-001, 003 | AC-021 |
| REQ-021 | Handle missing contact details | P2 | Recommended | US-001, 002 | AC-022 |
| REQ-022 | Check a changed data file before it is published | P2 | Recommended | US-005, 006 | AC-023 |
| REQ-023 | A data file that fails the check does not replace the published one | P2 | Recommended | US-005, 006 | AC-024 |
| REQ-024 | Meet WCAG 2.2 AA and the County accessibility standard | P1 | Confirmed, S4 | US-001, 002, 003, 005, 006, 007 | AC-025 to 028 |
| REQ-025 | Use made-up vendor names, people, emails and phone numbers. Service categories may be real | P1 | Confirmed, S3 | US-005 | AC-029 |
| REQ-026 | Keep real vendor and contract data out of the repository | P1 | Confirmed, S3 | US-005 | AC-030 |
| REQ-027 | Keep requests, purchases and invoices out of the app | P1 | Confirmed, S1 | US-002, 003, 005 | AC-031 |
| REQ-028 | Restrict money details in the data itself | Deferred | Recommended | US-004 | AC-032 |
| REQ-029 | Say when no saved information is available offline | P2 | Recommended | US-007 | AC-033 |
| REQ-030 | Ask for a shared password before showing the app, using the same login screen as Marin Budget | P1 | Confirmed, S3 | US-001, 002, 003, 007 | AC-034, 035 |
| REQ-032 | The home page is a set of cards, one for each tool. The Vendors card opens the vendor lookup | P1 | Confirmed, S3 | US-001, 002, 003, 007 | AC-037 |
| REQ-031 | Each vendor card opens that vendor\'s own page, in the layout every MarinOS app uses | P1 | Confirmed, S3 | US-001, 002, 003, 007 | AC-036 |
| REQ-033 | Install the app on a phone or tablet, with its own icon, so it opens like an app | P2 | Confirmed, S6 | US-001, 007 | AC-038 to 040 |

## 9. Content

Recommended wording. It is not yet approved.

- **App name:** Marin Emergency (Confirmed, S3)
- **Description:** Find emergency tools for County staff
- **Login:** Password; Log in; Incorrect password.
- **Page:** Vendor lookup; Service category; Matching vendors; Vendor; Contact; Phone; Email; Last updated: [date and time].
- **Demonstration notice:** This is a demonstration. All vendors and contacts are made up. Do not use them.
- **Vendor page:** vendor name; Categories; Contacts; Contact; Phone; Email; Last updated. Unknown vendor: This vendor is not in the list.
- **Offline:** You're offline. You're using the copy saved on this device. (The MarinOS status line, shared by every app.)
- **Saved copy on a weak connection:** The connection is slow or not working. Showing saved vendor information.
- **No saved data:** No saved vendor information is on this device. Connect to the internet to load it.
- **No results:** No approved vendors match your search.
- **Call and email:** the phone number and email address are the links, with an icon and words for screen readers added by MarinOS.
- **Missing contact:** Phone number not available. Email address not available.

## 10. Data

All records in this build are made up. (Confirmed, S3) The classes below are Recommended and are not official County classes.

| Entity | Field | Class for real data | Notes |
|---|---|---|---|
| Vendor | Identifier | Internal | |
| Vendor | Name | Internal | |
| Vendor | Service category | Internal | A vendor may have more than one |
| Contact | Name | Personal | A vendor may have more than one |
| Contact | Email | Personal | |
| Contact | Phone | Personal | May be missing |
| Dataset | Last updated | Internal | Date and time |

- **Service categories** (Confirmed, S3, S5): Aggregate Materials & Sand; Construction; Flood Barriers; Flood Control Materials; Heavy Equipment Rentals; Language Services; MRO Products & Industrial Supplies; Meal Delivery; PPE; Sandbag filling machine.
- **Format** (Recommended): one structured file in the repository, using Schema.org `Organization` and `ContactPoint`.
- **Made-up values** (Recommended): names such as "Example Vendor A", emails at `example.com`, phone numbers from the 555-0100 to 555-0199 range.
- **Relationships:** one vendor to many contacts and categories. (Inferred)
- **Not in this build:** contract status, contract values, spending limits, addresses and purchasing system fields. (Confirmed, S2, S3)
- **Real data later:** structure, eligibility rules, retention and ownership are Open questions.

## 11. Integrations

- **This build:** none beyond the shared MarinOS links and feeds. (Recommended)
- **Later:** the contract tracking spreadsheet kept by Finance and Administration is the source. (Confirmed, S1) Automatic retrieval is an Open question.
- Existing finance and resource request systems stay separate. (Inferred)

## 12. Accessibility

Target WCAG 2.2 AA. See `marin-digital-standards/accessibility`. (Confirmed, S4)

Project needs (Recommended):

- Category search, results and contact actions work by keyboard and screen reader.
- Offline, empty and error states are given in text and announced.
- Touch targets and text size suit outdoor phone use.
- Test on typical County devices.

## 13. Security

See `marin-digital-standards/security`.

- **Public:** the repository, the app's files and its made-up data.
- **Private:** nothing in this build. Real data must not be added. (Confirmed, S3)
- **Login screen:** a shared password checked in the browser. Only a hash is stored. Anyone can still request the files directly, and a short shared password can be guessed. `security.json` says so.
- **Roles:** none in the app. Purchasing authority stays with existing procedures.
- **Personal information:** none in this build. For real contact names, emails and phones, who may see them, how long they are kept and what is shown are Open questions (OQ-26).
- **External APIs and secrets:** no new ones.
- **Logging:** no tracking of vendor contact. (Confirmed, S1)
- **Offline copy:** holds only made-up data. Protections for real data are an Open question (OQ-18).
- **Dependencies:** the shared MarinOS shell. Review any addition.

## 15. Acceptance criteria

- **AC-001:** Given the published link, when a staff member opens it in a supported browser, then the app loads.
- **AC-002:** Given a 360-pixel-wide screen, when a user searches, then results and contacts are readable without sideways scrolling.
- **AC-003:** Deferred. Given an agreed spreadsheet structure, when it is loaded, then names, categories and contacts match eligible records.
- **AC-004:** Given the demonstration data, when a category is searched, then every made-up vendor in that category appears.
- **AC-005:** Given vendors in two categories, when one category is picked, then vendors only in the other do not appear.
- **AC-006:** Given a complete record, when viewed, then name, categories and contacts match the data file.
- **AC-007:** Given a phone number, when the number is selected, then the device receives the number and does not call without the user.
- **AC-008:** Given an email address, when the address is selected, then an addressed draft opens and nothing is sent.
- **AC-009:** Given a valid changed data file, when it is published, then connected users see the change.
- **AC-010:** Given newer published data, when a connected user opens the app, then the newer data appears.
- **AC-011:** Given a known update time in the data, when the app is viewed, then it shows that time.
- **AC-012:** Given data saved on the device, when the app opens without a connection, then the data is available.
- **AC-013:** Given saved data and no connection, when the device date moves ahead 30 days, then the data still opens. The 30 days is a test value, not a limit.
- **AC-014:** Given no connection, when saved data is shown, then the app says it is offline and shows the last update.
- **AC-015:** Given older saved data, when the connection returns and a refresh finishes, then newer data is shown.
- **AC-016:** Given any record, when viewed, then there are no create, edit or delete controls.
- **AC-017:** Given the app and its data file, when inspected, then there are no contract values or spending limits.
- **AC-018:** Deferred. Given an approved Logistics view, when an approved user views a record, then money details are correct.
- **AC-019:** Given a vendor record, when its actions are reviewed, then none submits a purchase or grants authority.
- **AC-020:** Retired (S3).
- **AC-021:** Given a search with no vendors, when it runs, then the no-results message appears.
- **AC-022:** Given a contact with email only, when viewed, then the phone shows as not available and there is no call action.
- **AC-023:** Given a data file with a missing required field, when the check runs, then it fails and names the problem.
- **AC-024:** Given a data file that fails the check, when publishing is attempted, then the published data stays the same.
- **AC-025:** Given keyboard-only use, when searching and using contacts, then every control works with visible focus.
- **AC-026:** Given a screen reader, when using the app, then controls have clear names and results are announced.
- **AC-027:** Given an offline, empty or error state, when shown, then the meaning does not depend on color.
- **AC-028:** Given the finished pages, when tested against WCAG 2.2 AA, then applicable criteria pass.
- **AC-029:** Given the repository and published files, when inspected, then every vendor name, person, email and phone number is made up.
- **AC-030:** Given a release, when its files and history are inspected, then they hold no real vendor or contract data.
- **AC-031:** Given the app, when its functions are reviewed, then there are no resource requests, purchases or invoices.
- **AC-032:** Deferred. Given restricted money details, when an unapproved user asks for them, then they are not returned.
- **AC-033:** Given the app saved on a device with no vendor data, when opened offline, then the no-saved-data message appears.
- **AC-034:** Given a new browser tab, when the app opens, then only the login screen shows, and a wrong password is refused.
- **AC-035:** Given the right password, when entered, then the app opens and stays open in that tab, including offline.
- **AC-036:** Given the vendor list, when a vendor's name is selected, then that vendor's page shows its categories and contacts, online or offline. Selecting a category there opens the list filtered to it.
- **AC-037:** Given the home page, when "Vendors" is selected, then the vendor list opens, online or offline.
- **AC-038:** Given a phone or tablet, when the app is added to its home screen, then the Marin Emergency icon and name appear, and the app opens in its own window.
- **AC-039:** Given the app opened once while connected, when it is opened from its icon with no connection, then the password screen and the vendor list work.
- **AC-040:** Given the app open in its own window, when on any page, then there is a way back to the home page without browser buttons.

## 16. Open questions

No question blocks this build. "Blocking" below means blocking use with real data.

| ID | Class | Question |
|---|---|---|
| OQ-01 | Blocking | What are the spreadsheet's structure, fields and identifiers? |
| OQ-02 | Blocking | Which vendors and contracts may be shown? |
| OQ-03 | Blocking | What are the contract status values and what do they mean? |
| OQ-04 | Important | Who updates the data and how do they hear about changes? |
| OQ-05 | Important | How long may an update take within a day? |
| OQ-06 | Important | Who cleans up contact details? |
| OQ-07 | Implementation decision | Category picker, keyword search or both? |
| OQ-08 | Implementation decision | How to show several contacts and categories? |
| OQ-09 | Blocking | How is purchasing authority set, and must the app check it? |
| OQ-10 | Important | What is the order of contact, resource request, approval and dispatch? |
| OQ-11 | Important | What should staff do when no vendor is available? |
| OQ-13 | Important | Are spending limits separate from contract values? (Logistics view) |
| OQ-14 | Important | Must role limits be enforced? (Logistics view) |
| OQ-15 | Blocking | Where will the app with real data be hosted? |
| OQ-16 | Blocking | How will staff sign in? |
| OQ-17 | Blocking | Who can approve sharing real data, and which parts? |
| OQ-18 | Implementation decision | How is offline data saved and refreshed? |
| OQ-19 | Important | What accessibility review is required? |
| OQ-20 | Important | Who tests, and who accepts the result? |
| OQ-21 | Important | How will success be measured? |
| OQ-22 | Important | Who owns and maintains the app long term? |
| OQ-23 | Important | When must it be ready for real use? |
| OQ-24 | Important | Which purchasing, records, security and retention policies apply? |
| OQ-26 | Blocking | For real contact details, who may see them, how long are they kept and what is shown? |

Closed on December 7, 2026 (S3): OQ-12 (Logistics view is deferred) and OQ-25 (the name is Marin Emergency).

## 17. Sources

- **S1:** Discovery interview, December 4, 2026. The transcript was not available when this spec was written; items come from the earlier draft's record of it.
- **S2:** Follow-up clarification from stakeholders, as recorded in the earlier draft.
- **S3:** Project owner decisions, December 7, 2026.
- **S4:** MarinOS accessibility and security standards in `marin-digital-standards`.
- **S5:** Service category list from the project's sample data.
- **S6:** Project owner approval, December 16, 2026.

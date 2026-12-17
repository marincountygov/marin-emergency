# Marin Emergency

Find emergency tools for County staff

The first tool is a vendor lookup.

**This is a demonstration.** Every vendor, person, email and phone number is made up. Do not use them.

- **Live app:** https://marincountygov.github.io/marin-emergency/
- **Audience:** Staff
- **Owner:** County of Marin
- **Status:** Alpha
- **Spec and brief:** [SPEC.md](SPEC.md), [PROJECT-BRIEF.md](PROJECT-BRIEF.md)

## What it does

- Opens on a home page with a card for each tool. The first is Vendors.
- Lists vendors, with search, a category filter and sorting.
- Gives each vendor its own page with call and email links. A category there opens the filtered list.
- Can be added to a phone's or tablet's home screen.
- Works offline after one visit while connected.
- Shows when the vendor data was last updated.

It does not make purchases, take resource requests or show money.

## Run and check

```bash
python3 -m http.server 8765 --bind 127.0.0.1   # then open http://127.0.0.1:8765/
bash scripts/check.sh                          # quick checks
bash scripts/check.sh --browser                # adds the browser tests
```

There is no build step. See [docs/development.md](docs/development.md) for how the app is put together.

## Password screen

Each page loads `assets/gate.js` first. Until the password is entered in the tab, the page is hidden and a password form shows. Only a SHA-256 hash of the password is in that file. To change it, replace `HASH` with the output of `printf '%s' NEWPASSWORD | shasum -a 256`, and update the browser tests.

**This is not access control.** The files are public and can be requested directly, and the tests in this public repository spell out the demonstration password. Do not put real data behind this screen.

## Update the vendor data

The data is in `data/vendors.json` (Schema.org `Organization` and `ContactPoint`). Do not add real data.

1. Edit the file and set `dateModified` to the current date and time.
2. Run `bash scripts/check.sh`. It names anything missing or not allowed.
3. Open a pull request. Merge only when its check passes.

## Files from your project material

`discovery/` holds source documents. Git ignores everything in it but its `README.md`. Never force-add a file there.

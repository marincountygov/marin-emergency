#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
RUN_BROWSER=0
case "${1:-}" in
  '') ;;
  --browser) RUN_BROWSER=1 ;;
  -h|--help)
    printf 'Usage: bash scripts/check.sh [--browser]\n'
    exit 0
    ;;
  *) printf 'Unknown option: %s\n' "$1" >&2; exit 2 ;;
esac
if [[ $# -gt 1 ]]; then
  printf 'Usage: bash scripts/check.sh [--browser]\n' >&2
  exit 2
fi
command -v python3 >/dev/null 2>&1 || {
  printf 'ERROR: Python 3 is required for template checks.\n' >&2
  exit 1
}

bash -n "$ROOT_DIR/scripts/check.sh"
python3 "$ROOT_DIR/scripts/sync-security-meta.py" --check
python3 "$ROOT_DIR/tests/validate_template.py"
python3 "$ROOT_DIR/tests/test_security_meta.py"
# The vendor data is made up and complete.
python3 "$ROOT_DIR/scripts/check-data.py"
python3 "$ROOT_DIR/tests/test_data.py"
python3 "$ROOT_DIR/vendor/marinos/audit-buttons.py" "$ROOT_DIR" --fail
# Lists copy, download, file reading and upload code the app does itself instead of the shell's helpers; it must list nothing.
python3 "$ROOT_DIR/vendor/marinos/audit-shared-helpers.py" "$ROOT_DIR" --fail
# A filter column, if the app has one, must come from filters.json and the shell. With no filter column this lists nothing.
python3 "$ROOT_DIR/vendor/marinos/audit-filter-column.py" "$ROOT_DIR" --fail
# An h1 has one of two sizes (Marin UI 1.41.0); this lists app CSS that sets its own size and must list nothing.
python3 "$ROOT_DIR/vendor/marinos/audit-h1.py" "$ROOT_DIR" --fail
# Outside code must be on the approved list (marin-digital-standards/security/dependencies.md). GitHub runs this on every pull request too.
if [[ -f "$ROOT_DIR/../marin-app-shell/scripts/audit-dependencies.py" && -f "$ROOT_DIR/../marin-digital-standards/security/approved-dependencies.json" ]]; then
  python3 "$ROOT_DIR/../marin-app-shell/scripts/audit-dependencies.py" "$ROOT_DIR" --fail
else
  printf 'SKIP: marin-app-shell and marin-digital-standards are not next to this repo; outside code was not checked.\n' >&2
fi
python3 "$ROOT_DIR/vendor/marinos/audit-footer.py" "$ROOT_DIR" --fail
python3 "$ROOT_DIR/vendor/marinos/audit-header.py" "$ROOT_DIR" --fail
# Phone, email, file and outside links get their icon and words from the shell (App Shell 2.20.0); it must list no problems.
python3 "$ROOT_DIR/vendor/marinos/audit-links.py" "$ROOT_DIR" --fail
# Card styles come from Marin UI (1.42.0); this lists copies and redrawn card surfaces and must list nothing.
python3 "$ROOT_DIR/vendor/marinos/audit-cards.py" "$ROOT_DIR" --fail
# Copy, Download, Share, Bookmark, Print, RSS and Expand come from <marin-actions> on every page (App Shell 2.21.0); it must list nothing.
python3 "$ROOT_DIR/vendor/marinos/audit-actions.py" "$ROOT_DIR" --fail
python3 "$ROOT_DIR/vendor/marinos/audit-descriptions.py" "$ROOT_DIR" --fail
# No chart library: the shell draws every chart (App Shell 3.13.0).
python3 "$ROOT_DIR/vendor/marinos/audit-charts.py" "$ROOT_DIR" --fail
# Every MarinOS address comes from the catalog (App Shell 3.14.0); this lists one written by hand and must list nothing.
python3 "$ROOT_DIR/vendor/marinos/audit-hosts.py" "$ROOT_DIR" --fail
python3 "$ROOT_DIR/vendor/marinos/audit-results.py" "$ROOT_DIR" --fail
# Heading levels, form field names and the main landmark (App Shell 2.11.0); it must list no problems.
python3 "$ROOT_DIR/vendor/marinos/audit-a11y.py" "$ROOT_DIR" --fail
# A home page that is a grid of cards lists them in home.json; this fails when the page does not match it (App Shell 2.17.0). Without home.json it does nothing.
python3 "$ROOT_DIR/vendor/marinos/build-home.py" "$ROOT_DIR" --check
# Install and offline files (App Shell 3.16.0): sw.js, the manifest and icons must match marin.yml pwa: and the pages.
python3 "$ROOT_DIR/vendor/marinos/audit-pwa.py" "$ROOT_DIR" --fail

if command -v node >/dev/null 2>&1; then
  node --check "$ROOT_DIR/vendor/marinos/marinos.js"
  node --check "$ROOT_DIR/assets/app.js"
  node --check "$ROOT_DIR/assets/gate.js"
  node --check "$ROOT_DIR/assets/data.js"
  node --check "$ROOT_DIR/assets/vendors.js"
  printf 'JavaScript syntax: PASS\n'
else
  printf 'SKIP: Node is unavailable; JavaScript syntax was not checked.\n' >&2
fi

if [[ "$RUN_BROWSER" == 1 ]]; then
  python3 "$ROOT_DIR/tests/browser_smoke.py"
  python3 "$ROOT_DIR/tests/browser_security.py"
  python3 "$ROOT_DIR/tests/browser_vendors.py"
  python3 "$ROOT_DIR/tests/browser_offline.py"
  # Install, offline and updates, shared by every app (App Shell 3.16.2), past the password screen (tests/unlock.js).
  # axe-core comes from the shell next to this repo.
  PWA_ARGS=(--init-script "$ROOT_DIR/tests/unlock.js")
  AXE="$ROOT_DIR/../marin-app-shell/tests/vendor/axe-core/axe.min.js"
  [[ -f "$AXE" ]] && PWA_ARGS+=(--axe "$AXE")
  python3 "$ROOT_DIR/vendor/marinos/browser-pwa.py" "$ROOT_DIR" "${PWA_ARGS[@]}"
else
  printf 'SKIP: Browser tests not requested; run with --browser to include them.\n'
fi
printf 'Requested checks completed successfully.\n'

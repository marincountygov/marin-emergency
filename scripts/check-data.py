#!/usr/bin/env python3
"""Check data/vendors.json before it is published.

This build holds made-up data only, so the check refuses anything that could be a real vendor, person, email or phone
number, and any field that is not listed here (contract values and spending limits among them).
"""
from __future__ import annotations

from datetime import datetime
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = (
    "Aggregate Materials & Sand",
    "Construction",
    "Flood Barriers",
    "Flood Control Materials",
    "Heavy Equipment Rentals",
    "Language Services",
    "MRO Products & Industrial Supplies",
    "Meal Delivery",
    "PPE",
    "Sandbag filling machine",
)
TOP = {"@context", "dateModified", "@graph"}
VENDOR = {"@type", "identifier", "name", "keywords", "contactPoint"}
CONTACT = {"@type", "name", "telephone", "email"}
PHONE = re.compile(r"\+1-\d{3}-555-01\d\d")
EMAIL = re.compile(r"[a-z0-9._-]+@(?:[a-z0-9-]+\.)*example\.com")


def fields(item, allowed, required, where, problems):
    if not isinstance(item, dict):
        problems.append(f"{where}: must be an object")
        return {}
    problems += [f"{where}: field not allowed: {key}" for key in sorted(set(item) - allowed)]
    problems += [f"{where}: missing {key}" for key in sorted(required) if not item.get(key)]
    return item


def made_up(value, where, problems):
    if value and not str(value).startswith("Example "):
        problems.append(f'{where}: name must be made up and start with "Example "')


def check(data) -> list[str]:
    problems: list[str] = []
    data = fields(data, TOP, TOP, "file", problems)
    updated = data.get("dateModified")
    if updated:
        try:
            if datetime.fromisoformat(str(updated)).tzinfo is None:
                problems.append("file: dateModified needs a time zone")
        except ValueError:
            problems.append("file: dateModified is not a date and time")
    seen = set()
    for number, vendor in enumerate(data.get("@graph") or [], 1):
        where = f"vendor {number}"
        vendor = fields(vendor, VENDOR, VENDOR, where, problems)
        made_up(vendor.get("name"), where, problems)
        identifier = vendor.get("identifier")
        if identifier in seen:
            problems.append(f"{where}: identifier used twice: {identifier}")
        seen.add(identifier)
        problems += [f"{where}: unknown category: {c}" for c in vendor.get("keywords") or [] if c not in CATEGORIES]
        for position, contact in enumerate(vendor.get("contactPoint") or [], 1):
            at = f"{where}, contact {position}"
            contact = fields(contact, CONTACT, {"@type", "name"}, at, problems)
            made_up(contact.get("name"), at, problems)
            phone, email = contact.get("telephone"), contact.get("email")
            if not phone and not email:
                problems.append(f"{at}: needs a telephone or an email")
            if phone and not PHONE.fullmatch(str(phone)):
                problems.append(f"{at}: telephone must be +1-NNN-555-01NN")
            if email and not EMAIL.fullmatch(str(email)):
                problems.append(f"{at}: email must be at example.com")
    return problems


def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data/vendors.json"
    try:
        problems = check(json.loads(path.read_text(encoding="utf-8")))
    except (OSError, ValueError) as error:
        problems = [f"cannot read the file: {error}"]
    for problem in problems:
        print(f"ERROR: {problem}", file=sys.stderr)
    if not problems:
        print("Vendor data: PASS")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())

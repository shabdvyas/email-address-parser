#!/usr/bin/env python3
"""Email Address Parser - extract, validate, dedupe and summarise email addresses.

Finds addresses in pasted text or a file, checks each one against a strict
format, removes duplicates (case-insensitive), and shows domain statistics.

Usage:
    python3 email_address_parser.py --text "Contact me at shabdvyas9@gmail.com or hello@shabdvyas.in"
    python3 email_address_parser.py --file contacts.txt
    python3 email_address_parser.py --demo
"""
import argparse
import re
import sys
from collections import Counter

FIND_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
STRICT_RE = re.compile(
    r"^[A-Za-z0-9](?:[A-Za-z0-9._%+-]{0,62}[A-Za-z0-9])?@"
    r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?"
    r"(?:\.[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?)+$"
)


def parse(text):
    """Return (valid, invalid, domains) for addresses found in text."""
    found = FIND_RE.findall(text)
    seen = set()
    valid, invalid = [], []
    for addr in found:
        key = addr.lower()
        if key in seen:
            continue
        seen.add(key)
        if STRICT_RE.match(addr) and ".." not in addr and len(addr) <= 254:
            valid.append(addr)
        else:
            invalid.append(addr)
    domains = Counter(a.split("@", 1)[1].lower() for a in valid)
    return valid, invalid, domains


def report(text):
    found_total = len(FIND_RE.findall(text))
    valid, invalid, domains = parse(text)
    print(f"Addresses found: {found_total}")
    print(f"Valid:           {len(valid)}")
    print(f"Invalid:         {len(invalid)}")
    if valid:
        print("\nValid addresses:")
        for addr in valid:
            print(f"  - {addr}")
    if invalid:
        print("\nInvalid addresses:")
        for addr in invalid:
            print(f"  - {addr}")
    if domains:
        print("\nBy domain:")
        for domain, count in domains.most_common():
            print(f"  {domain}: {count}")


def main():
    parser = argparse.ArgumentParser(description="Extract and validate email addresses from text.")
    parser.add_argument("--text", help="Text containing email addresses")
    parser.add_argument("--file", help="File to scan")
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args()

    if args.demo:
        report("Team: shabdvyas9@gmail.com, hello@shabdvyas.in, "
               "ShabdVyas9@GMAIL.com (duplicate), bad@@example.com, "
               "no-at-sign.example, asha@school.edu, ravi@school.edu, "
               "support@shincraftmotion.com")
        return
    if args.file:
        with open(args.file, encoding="utf-8") as f:
            text = f.read()
    elif args.text:
        text = args.text
    else:
        parser.error("give --text, --file, or --demo")
    report(text)


if __name__ == "__main__":
    main()

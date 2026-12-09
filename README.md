# Email Address Parser

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![Offline](https://img.shields.io/badge/Offline-Yes-brightgreen)

Extract email addresses from any text or file, validate them against a strict format, remove duplicates, and show domain statistics — fully offline.

## Features

- Finds addresses in pasted text or files with regex
- Strict validation (format, length, no double dots)
- Case-insensitive deduplication
- Domain breakdown (e.g. how many `@gmail.com` vs `@school.edu`)
- Demo mode shows valid, duplicate, and invalid examples

## How to Run

```bash
python3 email_address_parser.py --text "Contact me at shabdvyas9@gmail.com or hello@shabdvyas.in"
python3 email_address_parser.py --file contacts.txt
python3 email_address_parser.py --demo
```

## Example Output

```
Addresses found: 6
Valid:           5
Invalid:         0

Valid addresses:
  - shabdvyas9@gmail.com
  - hello@shabdvyas.in
  - asha@school.edu
  - ravi@school.edu
  - support@shincraftmotion.com

By domain:
  school.edu: 2
  gmail.com: 1
  shabdvyas.in: 1
  shincraftmotion.com: 1
```

## Author

**Shabd Vyas** — Junior AI Engineer

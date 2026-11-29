---
name: real-world-inputs
description: Use when code or a schema handles names, dates, time zones, money, phones, emails, addresses, or Unicode text.
---

# Real-World Inputs

Idea adapted from [kdeldycke/awesome-falsehood](https://github.com/kdeldycke/awesome-falsehood) (`readme.md`, CC0-1.0, © Kevin Deldycke and contributors): a curated index of "falsehoods programmers believe" articles. The list itself holds links, not rules; the checks below are written from scratch, with Korean cases added. See `UPGRADES.md`.

The failure this prevents: code that works on the developer's own name, address, and time zone, then rejects or corrupts real people's data. Pulling fields out of free text is `regex-first-extraction`; writing the tests first is `tdd`.

## Steps

1. **List the fields.** For each field the change stores, validates, compares, sorts, or formats, write the assumption the code makes ("이름은 성+이름 두 칸", "하루는 24시간").
2. **Check each assumption against the table below.** Where it is false, loosen the rule, store the raw value, or use a maintained library (`zoneinfo`/IANA tz, `libphonenumber`, `decimal`/integer minor units, ICU or `grapheme` segmentation). Validate only what the business needs; reject less, normalize on display.
3. **Add edge-case tests** for every assumption kept or loosened, using the examples in the table. Prefer real examples over invented ones.
4. **Report** at the end: `가정 점검: 필드 N개, 완화 M건, 남긴 가정 K건(이유)`. A kept assumption needs a reason (법정 서식, 외부 시스템 규격 등).

## Assumptions that are usually false

| Field | False assumption | Safer rule and test case |
|---|---|---|
| Name | Everyone has a given and a family name; family name is one syllable | One free-text `full_name` field; optional `display_name`. Test: `이`, `남궁민`, `O'Brien`, `José`, a 40-character romanized foreign name, a mononym |
| Name | Names are ASCII or Hangul only, have no spaces, never change | Accept any letters, spaces, `'`, `-`, `.`; keep history if names change. Test: `Mary-Jane van der Berg`, `Null`, `True` (string, not null) |
| Date | Every day has 24 hours; adding a month is adding 30 days | Store instants in UTC plus the IANA zone (`Asia/Seoul`), do calendar math in the local zone. Test: DST gap and overlap abroad, `2024-02-29 + 1 year`, `1월 31일 + 1개월` |
| Date | `YYYY` is the year; dates are unambiguous strings | Use ISO 8601 `yyyy-MM-dd`; week-year `YYYY` breaks in late December. Test: `2025-12-29` formatting, `03/04/2025` parsing |
| Date | Birthdays are solar dates | Store 양력/음력 flag if the service uses birthdays. Legal periods (초일 불산입 등): check the rule, compute with code (`compute-with-code`) |
| Money | Floats are fine; every currency has two decimals | Integer minor units or `Decimal`; decimals per currency (KRW 0, USD 2, BHD 3). Test: `0.1 + 0.2`, 10억 원 totals, rounding of 부가세 |
| Phone | Numbers are 11 digits starting with 010 | Store E.164 (`+82…`) via `libphonenumber`. Test: `02-123-4567`, `031-1234-5678`, `1588-1234`, a foreign number |
| Email | One `@`, a dot after it, lowercase-insensitive local part | Check only for one final `@` with text on both sides, then confirm by sending a mail. Test: `"a@b"@example.com`, `user+tag@sub.example.co.kr` |
| Address | Address has a street, number, and 6-digit postcode | Store the lines as entered; Korea has 도로명 and 지번 forms, 5-digit postcodes since 2015 (older data has 6). Test: both forms, `산 12-3`, an overseas address |
| Text | `len()` counts characters; upper/lower case round-trips | Count graphemes for user-facing limits, byte length for storage limits; normalize to NFC before comparing. Test: `👨‍👩‍👧`, decomposed `한` (NFD), `ß`, Turkish `İ` |
| ID | 주민등록번호 has a checksum and region digits | Numbers issued since October 2020 have random trailing digits; do not reject on checksum. Collect it only where a law requires it |
| Input | Text is just data | Escape for each output (HTML, SQL, CSV formula `=`, shell). Test: `<script>`, `'; DROP TABLE`, `=HYPERLINK(...)` |

## Done when

- Every listed field has its assumption written down, and each risky one is loosened or justified.
- The edge-case tests exist and pass, or failures are reported as found bugs.
- The `가정 점검` line is in the final message.

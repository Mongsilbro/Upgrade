"""Format a won amount the way Korean official documents require.

Usage: python3 won.py 113560   ->  금113,560원(금일십일만삼천오백육십원)

Every non-zero digit is written with its numeral, including 일 (일십, 일백, 일천, 일만),
following the example in the enforcement rule (시행규칙 제2조제2항).
"""
import sys

DIGITS = "영일이삼사오육칠팔구"
SMALL = ["", "십", "백", "천"]
BIG = ["", "만", "억", "조", "경"]


def hangul(n: int) -> str:
    if n == 0:
        return "영"
    out = []
    for gi, big in enumerate(BIG):
        group = (n // 10 ** (4 * gi)) % 10000
        if group == 0:
            continue
        part = ""
        for si in range(3, -1, -1):
            d = (group // 10 ** si) % 10
            if d:
                part += DIGITS[d] + SMALL[si]
        out.append(part + big)
    if n >= 10 ** 20:
        raise ValueError("amount too large")
    return "".join(reversed(out))


def gongmun(n: int) -> str:
    return f"금{n:,}원(금{hangul(n)}원)"


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        print(gongmun(int(arg.replace(",", ""))))

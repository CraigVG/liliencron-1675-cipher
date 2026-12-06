"""Count direct witnesses for R3 letter and syllable corrections outside development."""

import csv
import sys
from collections import Counter

from decode import ED, alignment, key

DEVELOPMENT = {
    "1675-01-05",
    "1675-01-12",
    "1675-01-19",
    "1675-01-26",
    "1675-02-09",
    "1675-02-16",
    "1675-02-23",
    "1675-03-30a",
    "1675-03-30b",
    "1675-05-22",
    "1675-06-21",
}
BLIND = {"1675-03-09", "1675-04-13"}


def main():
    corrected = {
        t: v for t, v in key().items() if v["kind"] in ("context", "row prediction")
    }
    blind, other = Counter(), Counter()
    first = {}
    for path in sorted((ED / "documents").glob("*/witness.txt")):
        date = path.parent.name
        if date in DEVELOPMENT:
            continue
        for side, row, pos, token, _, _ in alignment(path):
            if token not in corrected:
                continue
            counts = blind if date in BLIND else other
            counts[token] += 1
            first.setdefault(token, f"{date} {side}.{row}.{pos}")
    writer = csv.writer(
        sys.stdout,
        delimiter="\t",
        lineterminator="\n",
        quoting=csv.QUOTE_NONE,
        quotechar=None,
    )
    writer.writerow(
        (
            "token",
            "R3_value",
            "blind_slots",
            "other_new_letter_slots",
            "first_new_attestation",
        )
    )
    for token, entry in corrected.items():
        writer.writerow(
            (token, entry["value"], blind[token], other[token], first.get(token, "—"))
        )


if __name__ == "__main__":
    main()

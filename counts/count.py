"""Replay the published sure-word tally using Python 3."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
GRADES = {"sure", "probable", "restored", "unresolved"}


def read(name):
    with (HERE / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def report(label, rows, column="class"):
    grades = [row[column] for row in rows]
    if set(grades) - GRADES:
        raise ValueError(f"Unknown grade in {label}")
    total = len(grades)
    sure = grades.count("sure")
    share = f"{sure / total:.2%}" if total else "all clear"
    print(f"{label}: {sure}/{total} ({share})")


words = read("../evidence/round-5/word_ledger.tsv")
coverage = read("../documents/coverage.tsv")
dates = {row["dispatch"] for row in coverage}
if {row["dispatch"] for row in words} - dates:
    raise ValueError("Word ledger contains a dispatch missing from coverage.tsv")
for entry in coverage:
    date = entry["dispatch"]
    dispatch = [row for row in words if row["dispatch"] == date]
    if len(dispatch) != int(entry["cipher_words"]) or sum(
        row["grade"] == "sure" for row in dispatch
    ) != int(entry["sure"]):
        raise ValueError(f"Word ledger disagrees with coverage.tsv for {date}")
    report(date, dispatch, "grade")
report("All dispatches", words, "grade")

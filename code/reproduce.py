"""Reproduce the printed tables, holdout scores and independent blind-test counts."""

import csv
import hashlib
import json
import math
import re
import subprocess
import sys
from collections import Counter

from decode import ED, STRICT, alignment, key, key_decisions, review_rows, reviewed_slots
from score import run


def compare_scores(actual, expected, location="scores"):
    if isinstance(expected, dict):
        if actual.keys() != expected.keys():
            raise ValueError(location)
        for name in expected:
            compare_scores(actual[name], expected[name], location + "/" + name)
    elif isinstance(expected, float):
        if not math.isclose(actual, expected, rel_tol=1e-12, abs_tol=1e-12):
            raise ValueError((location, actual, expected))
    elif actual != expected:
        raise ValueError((location, actual, expected))


def check_review():
    evidence = ED / "evidence"
    frozen = (evidence / "blind_transcriptions.txt").read_bytes()
    if (
        hashlib.sha256(frozen).hexdigest()
        != "0d584d977cb82c88f5896353ec2aa03229ef8422007fee223f28c3428fcfc77f"
    ):
        raise ValueError("Independent blind witness has changed")
    tokens = []
    for line in frozen.decode().splitlines():
        if line and line[0] not in "@#":
            tokens.extend(re.sub(r"\{[^{}]*\}", "", line).split())
    values = key()
    hits = Counter(
        t
        for t in tokens
        if values.get(t, {}).get("kind") in ("context", "row prediction")
    )
    mapped = sum(t in values and values[t]["kind"] != "word conjecture" for t in tokens)
    if (len(tokens), mapped, len(hits), sum(hits.values())) != (805, 751, 8, 13):
        raise ValueError("Independent blind-test counts differ")
    slots = {}
    for path in (ED / "documents").glob("*/witness.txt"):
        for side, row, position, token, kind, _ in alignment(path):
            if kind != "clear":
                slots[path.parent.name, side, f"R{row}.{position}"] = token
    with (evidence / "adjudication.tsv").open() as f:
        reviewed = list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))
    for row in reviewed:
        expected = (
            row["codex_token"]
            if row["adjudication"] == "reviewer_error"
            else row["blind_token"]
        )
        if slots[row["dispatch"], row["side"], row["codex_ref"]] != expected:
            raise ValueError(row)
    checked = {"101L", "125R", "225L", "226R", "254L", "254R", "255L"}
    count = sum(side in checked for _, side, _ in slots)
    errors = sum(row["adjudication"] == "codex_error" for row in reviewed)
    print(
        f"Review of R3: {errors}/{count} errors. R4 agrees at all {len(reviewed)} adjudicated positions."
    )
    print(
        f"Independent blind transcription: {mapped}/{len(tokens)} mapped; {sum(hits.values())} hits across {len(hits)} revised signs."
    )


def check_round_five():
    rows = reviewed_slots()
    edits = {(r["dispatch"], r["address"]): (r["before"], r["after"], r["review_id"])
             for r in review_rows("witness_changes.tsv")}
    changes = {addr: (r["before"], r["after"], r["review_id"])
               for addr, r in rows.items() if r["before"] != r["after"]}
    assert changes == edits and len(edits) == 18
    aligned = {}
    for path in sorted((ED / "documents").glob("*/witness.txt")):
        for side, line, pos, token, kind, value in alignment(path):
            addr = (path.parent.name, f"{side}.{line}.{pos}")
            if addr in rows:
                r = rows[addr]
                assert token == r["after"] and (kind in STRICT) == (r["strict"] == "1"), addr
                aligned[addr] = r
    assert aligned.keys() == rows.keys()
    for code, decision in key_decisions().items():
        applied = {r["address"] for r in rows.values() if r["after"] == code
                   and r["application"] in {"reviewed value", "local exception"}}
        assert applied == set(decision["applied_addresses"].split()), code
    print(f"Round 5: {len(edits)} witness edits and {len(rows)} addressed readings verified.")


def main():
    if not __debug__:
        raise SystemExit("Run without -O so that alignment checks are enabled.")
    for script, target in [
        ("check.py", "documents/coverage.tsv"),
        ("correction_support.py", "evidence/correction_support.tsv"),
    ]:
        output = subprocess.check_output([sys.executable, "-B", ED / "code" / script])
        if output != (ED / target).read_bytes():
            raise ValueError(f"Regenerated {target} differs")
        print(f"{target} reproduced byte for byte.")
    with (ED / "evidence/correction_support.tsv").open() as stream:
        counts = [
            int(r["other_new_letter_slots"])
            for r in csv.DictReader(stream, delimiter="\t", quoting=csv.QUOTE_NONE)
        ]
    print(
        f"Post-freeze support: {sum(counts)} occurrences across {sum(n > 0 for n in counts)} revised signs."
    )
    check_review()
    check_round_five()
    scores = run()
    compare_scores(scores, json.loads((ED / "evidence/scores.json").read_text()))
    pooled = scores["pooled"]
    print(
        f"Frozen tests: {pooled['scored_tokens']} pooled signs, {pooled['trigrams']} trigrams; all twelve control results reproduced."
    )

    print("PASS: alignments, reviewed readings, coverage and frozen controls reproduced.")


if __name__ == "__main__":
    main()

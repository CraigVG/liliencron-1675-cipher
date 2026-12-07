"""Verify edition files against the inventory and calculate strict coverage."""
import csv
import sys

from collections import Counter

from decode import ED, WORD_HEADING, alignment, coverage, witness, word_reading, words_by_dispatch, review_rows

def main():
    with (ED / 'documents/inventory.tsv').open() as f:
        inventory = list(csv.DictReader(f, delimiter='\t'))
    reviews = {row["dispatch"]: row for row in review_rows("recount.tsv")}
    total = mapped = complete = total_words = total_sure = 0
    print("dispatch\tfolios\tedition\tslots\tmapped\tword_candidates\tunmapped\tuncertain\tstrict_pct\treviewed_words\tprobable_slots\tcipher_words\tsure\tprobable_words\trestored\tunresolved_words\tsure_pct")
    for entry in inventory:
        date = entry['date']
        directory = ED / 'documents' / date
        where = f"{entry['first_folio']}–{entry['last_folio']}"
        path = directory / 'witness.txt'
        expected_sides = entry['sides'].split()
        actual_sides = [line[1:] for line in path.read_text().splitlines() if line.startswith('@')]
        assert actual_sides == expected_sides, (date, actual_sides, expected_sides)
        assert set(side for side, _, _ in witness(path)) == set(expected_sides), date
        for name in ('german.md', 'english.md'):
            assert (directory / name).read_text().strip(), (date, name)
        with (directory / 'alignment.tsv').open() as f:
            recorded = list(csv.reader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
        expected = [[str(v) for v in row] for row in alignment(path)]
        assert recorded[1:] == expected, date
        c = coverage(path)
        n, m = c['slots'], c['letters_syllables']
        words = words_by_dispatch()[date]
        grades = Counter(w["grade"] for w in words)
        strict_pct = f"{100*m/n:.2f}" if n else "clear"
        sure = grades["sure"]
        nw = len(words)
        sure_pct = f"{100*sure/nw:.2f}" if nw else "clear"
        record = reviews[date]
        for field, actual in {"strict": m, "cipher_slots": n, "cipher_words": nw,
                              **{g: grades[g] for g in ("sure", "probable", "restored", "unresolved")}}.items():
            if int(record[field]) != actual:
                raise ValueError((date, field, actual, record[field]))
        german = (directory / "german.md").read_text()
        _, marker, body = german.partition(WORD_HEADING)
        if marker + body != word_reading(path):
            raise ValueError(f"{date}: reviewed reading differs")
        print(date, where, "edited", n, m, c["conjectural_words"], c["unknown"], c["uncertain"],
              strict_pct, c["reviewed_words"], c["probable"], nw, sure, grades["probable"],
              grades["restored"], grades["unresolved"], sure_pct, sep="\t")
        total_sure += sure
        total_words += nw
        total += n
        mapped += m
        complete += 1
    pooled = reviews["pooled"]
    assert (mapped, total, total_sure, total_words) == tuple(int(pooled[k]) for k in ("strict", "cipher_slots", "sure", "cipher_words"))
    print(f"{total_sure}/{total_words} sure words ({total_sure/total_words:.2%}).", file=sys.stderr)
    print(f'{complete}/{len(inventory)} dispatches edited; {mapped}/{total} cipher slots mapped.', file=sys.stderr)

if __name__ == '__main__':
    main()

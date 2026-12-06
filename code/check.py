"""Verify edition files against the inventory and calculate strict coverage."""
import csv
import sys

from decode import ED, alignment, coverage, witness

def main():
    with (ED / 'documents/inventory.tsv').open() as f:
        inventory = list(csv.DictReader(f, delimiter='\t'))
    total = mapped = complete = 0
    print("dispatch\tfolios\tedition\tslots\tmapped\tword_candidates\tunmapped\tuncertain\tstrict_pct")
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
        pct = f'{100*m/n:.1f}' if n else 'clear'
        print(date,where,'edited',n,m,c['conjectural_words'],c['unknown'],c['uncertain'],pct,sep='\t')
        total += n
        mapped += m
        complete += 1
    print(f'{complete}/{len(inventory)} dispatches edited; {mapped}/{total} cipher slots mapped.', file=sys.stderr)

if __name__ == '__main__':
    main()

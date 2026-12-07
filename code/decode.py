"""Align copied clear text and individual cipher signs to the frozen key and the addressed round-5 decisions."""
import argparse
import csv
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

ED = Path(__file__).resolve().parents[1]
KEY = ED/'key/v3.0.json'
def key():
    expected = (ED/'key/v3.0.sha256').read_text().split()[0]
    if hashlib.sha256(KEY.read_bytes()).hexdigest() != expected:
        raise ValueError("key digest")
    return json.loads(KEY.read_text())
def witness(path):
    for line in path.read_text().splitlines():
        if line.startswith('@'):
            side, n = line[1:], 0
        elif line:
            n += 1
            tokens = re.findall(r'\{[^{}]+\}|[^\s{}]+',line)
            if ' '.join(tokens) != line:
                raise ValueError((path,side,n,line))
            yield side,n,tokens


REVIEW = ED / "evidence" / "round-5"
STRICT = {"inherited", "context", "row prediction", "reviewed sign"}


@lru_cache(maxsize=None)
def review_rows(name):
    with (REVIEW / name).open() as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


@lru_cache(maxsize=1)
def reviewed_slots():
    return {(r["dispatch"], r["address"]): r for r in review_rows("slot_ledger.tsv")}


@lru_cache(maxsize=1)
def key_decisions():
    return {row["code"]: row for row in review_rows("key_changes.tsv")}


WORD_KINDS = {"native_word_referent", "native_word_block", "review_upgraded_word"}


def reviewed_assignment(row, token, kind, value):
    if token != row["after"]:
        raise ValueError(f"Witness differs at {row['address']}")
    action = row["application"]
    if action in {"reviewed value", "local exception"}:
        decision = key_decisions()[token]
        if (action == "reviewed value" and decision["disposition"] == "sure"
                and decision["kind"] not in WORD_KINDS):
            return "reviewed sign", row["value"]
        if row["word_grade"] == "sure":
            return "reviewed word", row["value"]
        return "probable", f"[{token}: {row['value']}?]"
    if action in {"rejected proposal", "outside supported scope", "corrupt occurrence"}:
        return ("uncertain" if token.endswith("?") else "unmapped"), f"[{token}]"
    return kind, value


def alignment(path, reviewed=True):
    slots = reviewed_slots() if reviewed else {}
    values = key()
    for side,n,tokens in witness(path):
        for pos,t in enumerate(tokens,1):
            if t.startswith('{'):
                kind,value='clear',t[1:-1]
            elif t.endswith('?'):
                kind,value='uncertain','['+t+']'
            elif t in values:
                kind,value=values[t]['kind'],values[t]['value']
                if kind=='word conjecture':
                    value=f'[{t}: {value}?]'
            else:
                kind,value='unmapped','['+t+']'
            decision = slots.get((path.parent.name, f"{side}.{n}.{pos}"))
            if decision:
                kind, value = reviewed_assignment(decision, t, kind, value)
            yield side,n,pos,t,kind,value

def coverage(path):
    counts=Counter(row[-2] for row in alignment(path))
    total=sum(counts.values())-counts['clear']
    conjecture=counts['word conjecture']
    mapped = sum(counts[kind] for kind in STRICT)
    return dict(slots=total, letters_syllables=mapped, conjectural_words=conjecture,
                reviewed_words=counts["reviewed word"], probable=counts["probable"],
                unknown=counts['unmapped'], uncertain=counts['uncertain'])


WORD_HEADING = "## Chiffrierte Passagen nach der fünften Lesung"


@lru_cache(maxsize=1)
def words_by_dispatch():
    words = defaultdict(list)
    for row in review_rows("word_ledger.tsv"):
        words[row["dispatch"]].append(row)
    return words


def word_reading(path):
    """Group the reviewed diplomatic words by cipher passage between clear texts."""
    words = words_by_dispatch()[path.parent.name]
    if not words:
        return ""
    runs = {}
    run = None
    for side, n, pos, token, kind, value in alignment(path):
        addr = f"{side}.{n}.{pos}"
        if kind == "clear":
            run = None
        else:
            if run is None:
                run = addr
            runs[addr] = run
    paragraphs = defaultdict(list)
    for word in words:
        start, _, end = word["span"].partition("–")
        passage = runs[start]
        if end and runs[end] != passage:
            raise ValueError(word["span"])
        value = word["reading"]
        grade = word["grade"]
        if grade == "probable":
            value = f"‹{value}›"
        elif grade == "restored":
            value = f"⟨{value}⟩"
        elif grade == "unresolved":
            value = f"⌜{value}⌝"
        elif grade != "sure":
            raise ValueError(grade)
        paragraphs[passage].append(value)
    legend = "Leseschlüssel: sicher · ‹wahrscheinlich› · ⟨ergänzt⟩ · ⌜ungelöst⌝. Die Adressen bezeichnen den Beginn jeder chiffrierten Passage."
    return "\n\n".join([WORD_HEADING, legend] + [
        f"**{addr}**  " + " ".join(parts) for addr, parts in paragraphs.items()
    ]) + "\n"


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('date')
    ap.add_argument('--reading',action='store_true')
    ap.add_argument('--words', action='store_true', help='render reviewed German cipher passages')
    args=ap.parse_args()
    path=ED/'documents'/args.date/'witness.txt'
    if args.words:
        sys.stdout.write(word_reading(path))
    elif args.reading:
        import itertools
        for (side,n),rows in itertools.groupby(alignment(path),lambda row:row[:2]):
            print(side,n,''.join(' '+r[-1]+' ' if r[-2]=='clear' else r[-1] for r in rows))
    else:
        writer=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n',quoting=csv.QUOTE_NONE,quotechar=None)
        writer.writerow(('side','row','position','token','status','reading'))
        writer.writerows(alignment(path))

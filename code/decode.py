"""Align copied clear text and individual cipher signs to the frozen R3 key."""
import argparse
import csv
import hashlib
import json
import re
import sys
from collections import Counter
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
def alignment(path):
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
            yield side,n,pos,t,kind,value
def coverage(path):
    counts=Counter(row[-2] for row in alignment(path))
    total=sum(counts.values())-counts['clear']
    conjecture=counts['word conjecture']
    mapped=total-conjecture-counts['unmapped']-counts['uncertain']
    return dict(slots=total, letters_syllables=mapped, conjectural_words=conjecture,
                unknown=counts['unmapped'], uncertain=counts['uncertain'])
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('date')
    ap.add_argument('--reading',action='store_true')
    args=ap.parse_args()
    path=ED/'documents'/args.date/'witness.txt'
    if args.reading:
        import itertools
        for (side,n),rows in itertools.groupby(alignment(path),lambda row:row[:2]):
            print(side,n,''.join(' '+r[-1]+' ' if r[-2]=='clear' else r[-1] for r in rows))
    else:
        writer=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n',quoting=csv.QUOTE_NONE,quotechar=None)
        writer.writerow(('side','row','position','token','status','reading'))
        writer.writerows(alignment(path))

"""Score the frozen holdout witnesses. Print JSON without changing the reference results."""

import gzip
import hashlib
import json
import random
import re
import unicodedata
from string import ascii_lowercase

from decode import ED, alignment, key
from trigrams import build, measure, simulate, stats


def norm(text):
    return re.sub("[^a-z]", "", unicodedata.normalize("NFKD", text.casefold()))


def read_corpus(language, digest):
    path = ED / "code" / "inputs" / (language + ".txt.gz")
    data = gzip.decompress(path.read_bytes())
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f"Invalid corpus digest for {path}")
    return data.decode("ascii")


def run():
    witnesses = {}
    for line in (ED / "evidence/test.sha256").read_text().splitlines():
        digest, name = line.split()
        path = ED / name
        witnesses[path.parent.name] = path
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Frozen witness changed: {name}")
    de = read_corpus(
        "de", "74fc4a9a1b960e4e98032d2bfcaad371643b6f6473d2272d1ec019f09ade0168"
    )
    fr = read_corpus(
        "fr", "ad53afab5d1f4247b0d1d99569142a9dae2bff5637b045677cda83be1d3a6664"
    )
    lm, _ = build(de)
    flm, sampler = build(fr)
    vocab = {
        k: norm(d["value"]) for k, d in key().items() if d["kind"] != "word conjecture"
    }
    tests = {}
    for label in ("1675-03-09", "1675-04-13", "pooled"):
        files = ["1675-03-09", "1675-04-13"] if label == "pooled" else [label]
        spans = []
        for doc in files:
            previous = None
            for side, _, __, t, kind, value in alignment(
                witnesses[doc], reviewed=False
            ):
                if t not in vocab:
                    previous = None
                    continue
                if previous != side:
                    spans.append([])
                previous = side
                spans[-1].append(t)

        def decode(k):
            return ["".join(k[t] for t in s) for s in spans]

        text = decode(vocab)
        types = sorted(set(t for s in spans for t in s))
        lengths = list(map(len, text))
        obs = measure(text, lm)
        delta = obs - measure(text, flm)
        rng = random.Random(16750309)
        draws = [[] for _ in range(4)]
        for _ in range(1999):
            vals = [vocab[t] for t in types]
            rng.shuffle(vals)
            draws[0].append(measure(decode(dict(zip(types, vals))), lm))
            draws[1].append(
                measure(
                    ["".join(vocab[t] for t in rng.sample(s, len(s))) for s in spans],
                    lm,
                )
            )
            trans = {}
            for family in ("aeiouy", "bcdfghjklmnpqrstvwxz"):
                trans.update(zip(family, rng.sample(family, len(family))))
            assert set(trans) == set(ascii_lowercase)
            draws[2].append(
                measure([s.translate(str.maketrans(trans)) for s in text], lm)
            )
            sample = simulate(lengths, fr, sampler, rng)
            draws[3].append(measure(sample, lm) - measure(sample, flm))
        tests[label] = dict(
            scored_tokens=sum(map(len, spans)),
            trigrams=sum(max(0, n - 2) for n in lengths),
            tests={
                name: stats(dist, delta if i == 3 else obs)
                for i, (name, dist) in enumerate(
                    zip(("key", "order", "structure", "French"), draws)
                )
            },
        )
    return tests


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))

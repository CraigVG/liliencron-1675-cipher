"""Character trigram scoring and the length-matched French control."""

import bisect
import itertools
import math
import statistics
import string
from collections import Counter


def build(corpus):
    tri = Counter(corpus[i : i + 3] for i in range(len(corpus) - 2))
    bi = Counter(corpus[i : i + 2] for i in range(len(corpus) - 1))
    V = len(set(corpus)) + 1
    alphabet = string.ascii_lowercase
    score = {}
    sampling = {}
    for a, b in itertools.product(alphabet, repeat=2):
        ctx = a + b
        weights = [tri[ctx + c] + 0.1 for c in alphabet]
        sampling[ctx] = list(itertools.accumulate(weights))
        for c, w in zip(alphabet, weights):
            score[ctx + c] = math.log(w / (bi[ctx] + 0.1 * V))
    return score, sampling


def measure(strings, lm):
    total = n = 0
    for s in strings:
        for i in range(len(s) - 2):
            total += lm[s[i : i + 3]]
            n += 1
    return total / n


def simulate(lengths, fr, sampling, rng):
    out = []
    for n in lengths:
        start = rng.randrange(len(fr) - 2)
        a, b = fr[start : start + 2]
        chars = [a, b][:n]
        for _ in range(2, n):
            c = string.ascii_lowercase[
                bisect.bisect(sampling[a + b], rng.random() * sampling[a + b][-1])
            ]
            chars.append(c)
            a, b = b, c
        out.append("".join(chars))
    return out


def stats(values, obs):
    hi = sum(x >= obs for x in values)
    return dict(
        observed=obs,
        mean=statistics.mean(values),
        best=max(values),
        sd=statistics.stdev(values),
        exceedances=hi,
        p=(hi + 1) / (len(values) + 1),
    )

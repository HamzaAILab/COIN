"""COIN, Ibrahim, Missaoui & Messaoudi (2019), Algorithm 1."""
import argparse
import csv
import json
import math
from collections import Counter
from itertools import combinations
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"


def read_graph(path):
    graph = {}
    with open(path, encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            a, b = row["source"].strip(), (row["target"] or "").strip()
            if not a:
                raise ValueError("Missing source")
            graph.setdefault(a, set())
            if b and a != b:
                graph[a].add(b)
                graph.setdefault(b, set()).add(a)
    if not graph:
        raise ValueError("Expected CSV with source,target columns and at least one node")
    return graph


def key(x):
    return (0, int(x), x) if x.isdecimal() else (1, x)


def ordered(group):
    return sorted(group, key=key)


def concepts(g):
    """Pivoted Bron–Kerbosch on open neighborhoods, emitting A = A'."""
    def visit(r, p, x):
        if not p and not x:
            yield r
            return
        pivot = min(p | x, key=lambda v: (-len(p & g[v]), key(v)))
        for v in ordered(p - g[pivot]):
            yield from visit(r | {v}, p & g[v], x & g[v])
            p.remove(v)
            x.add(v)
    yield from visit(set(), set(g), set())


def halton_masks(k, n):
    primes = []
    candidate = 2
    while len(primes) < k:
        if all(candidate % p for p in primes if p*p <= candidate):
            primes.append(candidate)
        candidate += 1
    for i in range(1, n+1):
        mask = 0
        for j, base in enumerate(primes):
            a, numerator, denominator = i, 0, 1
            while a:
                a, digit = divmod(a, base)
                numerator = numerator * base + digit
                denominator *= base
            if 2*numerator >= denominator:
                mask |= 1 << j
        yield mask


def stability(g, c, samples=0):
    # A subset preserves the intent iff no external vertex covers the subset.
    nodes = ordered(c)
    forbidden = {sum(1 << i for i, v in enumerate(nodes) if v in g[u])
                 for u in g.keys() - c}
    total = 1 << len(c)
    if not forbidden:
        return 1.0  # empty derivation is the full universe
    if forbidden == {0}:
        return (total-1)/total
    if samples and len(c) > 2:
        masks, count = halton_masks(len(c), samples), samples
    else:
        if len(c) > 22:
            raise ValueError("Use --samples 4096 for nonisolated cliques above size 22")
        masks, count = range(total), total
    return sum(all(m & ~f for f in forbidden) for m in masks)/count


def detect(g, samples=0, order="first"):
    if samples < 0 or order not in ("first", "largest"):
        raise ValueError("Invalid samples or order")
    final, active, trace, merges = [], [], [], []
    for c in concepts(g):
        score = stability(g, c, samples)
        # Structural equivalent of the upper-bound test avoids sampling error.
        if all(len(g[v]) == len(c)-1 for v in c):
            action = "isolated"
            final.append(c)
        elif len(c) == 2 and score == .25:
            action = "cut"
        else:
            action = "retain"
            active.append(c)
        trace.append(dict(nodes=ordered(c), stability=score, action=action))
    while True:
        active.sort(key=lambda c: (-len(c) if order == "largest" else 0,
                                   tuple(map(key, ordered(c)))))
        for i, j in combinations(range(len(active)), 2):
            a, b = active[i], active[j]
            if len(a & b) >= min(len(a), len(b))-1:
                merges.append([ordered(a), ordered(b)])
                active.pop(j)
                active[i] = a | b
                break
        else:
            break
    groups = sorted(map(ordered, final + active), key=lambda c: tuple(map(key, c)))
    freq = Counter(v for c in groups for v in c)
    return dict(communities=groups, concepts=trace, merges=merges,
                uncovered=ordered(g.keys()-freq.keys()),
                overlapping=ordered(v for v in freq if freq[v] > 1))


def nmi(truth, prediction):
    if not truth or truth.keys() != prediction.keys():
        raise ValueError("Labels must cover exactly the same nodes")
    n = len(truth)
    a, b = Counter(truth.values()), Counter(prediction.values())
    joint = Counter((t, prediction[v]) for v, t in truth.items())
    mi = sum(k/n * math.log(n*k/(a[i]*b[j])) for (i,j), k in joint.items())
    h = -sum(k/n * math.log(k/n) for d in (a,b) for k in d.values())
    return 2*mi/h if h else 1.0


def run(path, labels=None, samples=0, order="first"):
    g = read_graph(path)
    out = detect(g, samples, order)
    out.update(nodes=ordered(g), edges=[[u,v] for u in ordered(g)
               for v in ordered(g[u]) if key(u)<key(v)], samples=samples, order=order,
               nmi=None)
    if labels and not (out["uncovered"] or out["overlapping"]):
        with open(labels, encoding="utf-8-sig", newline="") as f:
            truth = {r["node"]:r["label"] for r in csv.DictReader(f)}
        out["nmi"] = nmi(truth, {v:i for i,c in enumerate(out["communities"]) for v in c})
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", nargs="?", default=DATA/"figure3.csv")
    parser.add_argument("--labels")
    parser.add_argument("--samples", type=int, default=0)
    parser.add_argument("--order", choices=["first","largest"], default="first")
    parser.add_argument("--output")
    args = parser.parse_args()
    result = run(args.graph, args.labels, args.samples, args.order)
    if args.output:
        Path(args.output).write_text(json.dumps(result, indent=2), encoding="utf8")
    print(json.dumps({k: result[k] for k in ("communities","uncovered","overlapping","nmi")}))

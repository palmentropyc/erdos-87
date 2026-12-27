#!/usr/bin/env python3
"""Exact finite checks for PROOF.md (integers and fractions only, standard library; networkx only for its list of small graphs).

  leaves     the recursion count of Section 3 equals the closed formula, and the bound holds for known Ramsey numbers
  clique     omega(G) >= 2 chi(G) - |V(G)| for every graph with at most 7 vertices
  algebra    the minimisation at the end of the proof of Theorem 4
  telescope  the counting step of Theorem 3

--mutate NAME runs an altered copy, which must fail.
"""
import argparse
import itertools
import random
import sys
from fractions import Fraction as F
from math import comb

FAIL = []


def need(cond, text):
    if not cond:
        FAIL.append(text)


def leaves(mutate):
    n = 0
    for k in range(1, 41):
        for w in range(1, k + 1):
            t = [[0] * (k + 1) for _ in range(k + 1)]
            for a in range(1, k + 1):
                for b in range(1, k + 1):
                    t[a][b] = 1 if a <= w and b <= w else t[a - 1][b] + t[a][b - 1]
            bound = 2 * comb(2 * k - w - 1, k - 1)
            if mutate == "leaves":
                bound = comb(2 * k - w - 1, k - 1)
            if k > w:
                exact = 2 * (comb(2 * k - w - 1, k - w) - comb(2 * k - 2 * w - 1, k - w))
                need(t[k][k] == exact, f"leaf count k={k} w={w}")
            need(t[k][k] <= bound, f"leaf bound k={k} w={w}")
            n += 1
    known = {1: (1, 1), 2: (2, 2), 3: (6, 6), 4: (18, 18), 5: (43, 46)}  # lower and upper values of R(k)
    for k in known:
        for w in range(1, k + 1):
            need(known[k][1] <= 2 * comb(2 * k - w - 1, k - 1) * known[w][0], f"known value k={k} w={w}")
    print(f"leaves: {n} pairs (k, omega) with k <= 40, and R(1..5)")


def chromatic(n, adj):
    if n == 0:
        return 0
    for c in range(1, n + 1):
        col = [-1] * n

        def go(v, used):
            if v == n:
                return True
            for x in range(min(used + 1, c)):
                if all(col[u] != x for u in adj[v] if u < v):
                    col[v] = x
                    if go(v + 1, max(used, x + 1)):
                        return True
            col[v] = -1
            return False

        if go(0, 0):
            return c
    return n


def clique(mutate):
    from networkx.generators.atlas import graph_atlas_g

    shift = 1 if mutate == "clique" else 0
    n = 0
    for g in graph_atlas_g():
        v = g.number_of_nodes()
        if v == 0:
            continue
        adj = [set(g[i]) for i in range(v)]
        w = max(len(s) for r in range(1, v + 1) for s in itertools.combinations(range(v), r)
                if all(b in adj[a] for a, b in itertools.combinations(s, 2)))
        need(w >= 2 * chromatic(v, adj) - v + shift, f"clique bound on a graph with {v} vertices")
        n += 1
    need(n == 1252, "the list must have the 1252 graphs with 1 to 7 vertices")
    print(f"clique: {n} graphs with 1 to 7 vertices")


def algebra(mutate):
    """W/s >= max(k + x, 2(k - r) - 2 d x/(1 - d)) implies W/s >= 2(k - r)/(1 + d), where x = X/s and r stands for sqrt(k)."""
    rnd = random.Random(87)
    n = 0
    for _ in range(4000):
        k = rnd.randint(2, 10**6)
        d = F(rnd.randint(1, 999), 1000)
        r = F(rnd.randint(0, k), 3)      # any value up to k/3
        for x in [F(0), F(k), F(k, 2), F(rnd.randint(0, 10**7), 3), (1 - d) * (k - 2 * r) / (1 + d)]:
            total = k + x + max(F(0), k + x - 2 * r - 2 * x / (1 - d))
            goal = 2 * (k - r) / (1 + d) if mutate != "algebra" else 2 * (k - r) / (1 + d / 2)
            need(total >= goal, "minimisation")
        n += 1
    print(f"algebra: {n} random parameter sets, extremal points included")


def telescope(mutate):
    rnd = random.Random(1987)
    n = 0

    def run(seq, s, p, q):               # theta = p/q ; exceptional k: r(k) > 4^(s/theta) r(k-s)
        nonlocal n
        big = len(seq) - 1
        need(all(seq[i] <= seq[i + 1] for i in range(1, big)) and all(1 <= seq[i] <= 4**i for i in range(1, big + 1)),
             "the sequence must be nondecreasing and at most 4^k")
        half = 2 if mutate == "telescope" else 1
        bad = sum(1 for k in range(s + 1, big + 1) if seq[k]**(half * p) > 4**(s * q) * seq[k - s]**(half * p))
        need(bad * q <= p * big, f"too many exceptional k: {bad} of {big}, s={s}, theta={p}/{q}")
        n += 1

    for period in range(1, 7):           # jumps as large as 4^k allows
        seq = [0] + [4**(period * (k // period)) for k in range(1, 61)]
        for s in (1, 2, 3):
            for p, q in ((1, 2), (1, 3), (1, 4), (2, 5)):
                run(seq, s, p, q)
    for _ in range(300):
        seq = [0, 1]
        for k in range(2, 61):
            seq.append(seq[-1] if rnd.random() < 0.6 else rnd.randint(seq[-1], 4**k))
        run(seq, rnd.randint(1, 4), 1, rnd.randint(2, 6))
    print(f"telescope: {n} sequences")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--mutate", default="", choices=["", "leaves", "clique", "algebra", "telescope"])
    m = ap.parse_args().mutate
    for f in (leaves, clique, algebra, telescope):
        if not m or f.__name__ == m:
            f(m)
    if FAIL:
        print(f"RESULT FAILURES: {len(FAIL)}, first: {FAIL[0]}")
        sys.exit(1)
    print("RESULT OK")

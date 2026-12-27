#!/usr/bin/env python3
"""The decimal values quoted in PROOF.md, with interval arithmetic (mpmath.iv).

--scale X multiplies the values x of (3.1) by X; with X = 1.01 the check must fail.
"""
import argparse
import sys

from mpmath import iv

iv.dps = 40
FAIL = []


def need(cond, text):
    print(("  true   " if cond else "  FALSE  ") + text)
    if not cond:
        FAIL.append(text)


def lg(x):
    return iv.log(x) / iv.log(iv.mpf(2))


def h(d):
    return (1 + d) * lg(1 + d) - d * lg(d)


ap = argparse.ArgumentParser()
ap.add_argument("--scale", default="1")
scale = iv.mpf(ap.parse_args().scale)
r2 = iv.sqrt(iv.mpf(2))
need((4 * iv.exp(-iv.mpf("0.14") / iv.exp(iv.mpf(1)))).b < 3.7993, "4 exp(-0.14/e) < 3.7993")
need(iv.exp(iv.mpf("1.088928619100")).b < 2.9711, "exp(1.0889286191) < 2.9711")
for c, one, two in (("3.7993", "0.6278", "0.4736"), ("3.546", "0.6012", "0.4360"), ("2.9711", "0.5241", "0.3269")):
    need((1 - r2 / iv.mpf(c) - iv.mpf(one)).b < 0, f"1 - sqrt(2)/{c} < {one}")
    need((1 - 2 / iv.mpf(c) - iv.mpf(two)).b < 0, f"1 - 2/{c} < {two}")
need((72 * r2).b < 102, "72 sqrt(2) < 102")
need(102 * 2 * 102 * 2 == 41616, "102 sqrt(t) < 1/2 exactly if t < 1/41616")
for e, d in (("0.1", "0.0217"), ("0.25", "0.0809"), ("0.5", "0.2938")):
    need((h(iv.mpf(d) * scale) + lg(1 - iv.mpf(e))).b < 0, f"h({d}) < log2(1/(1-{e}))")
if FAIL:
    print(f"RESULT FAILURES: {len(FAIL)}, first: {FAIL[0]}")
    sys.exit(1)
print("RESULT OK")

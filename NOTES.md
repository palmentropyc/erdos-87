# Notes, Problem 87

## Status checks
`ops/status.py 87`: open, claim none (twice, 27 December 2026). `ops/mm.py 87`: open for partials, 4 counted, 0 set aside. Pages read: the problem page, the working report and the four submissions (cf4x83, watm0p, numshv, yrc5mn), all finite bounds for χ = 5, 6.

## Searches (27 December 2026)
* DataCite (`ops/prior.py`, `ops/dcs.py`, `ops/ztitle.py`, `ops/zfile.py`): "Erdős problem 87", "Ramsey numbers by chromatic number", "Ramsey number graph with chromatic number k smallest", "Ramsey number k-chromatic graph lower bound random coloring clique number", "average degree of critical graphs with bounded clique number", "color-critical graphs density clique number list coloring", "critical graphs average degree". Nothing on the problem or on Theorem 4. OpenAlex answered 429 every time.
* A note of 16 December 2026 on Zenodo (25306287, Correia) claims χ ≤ (1−z)(Δ+1)+zω with z = 0.146 for large Δ. It concerns the maximum degree and not a local version, so it does not give Theorem 4. Only its abstract was read.
* arXiv API: "critical graphs" with "clique number", "average degree", "Reed"; "Ramsey number" with "chromatic number"; "diagonal Ramsey" with "upper bound"; "maximum average degree" with "clique number". Found the two papers of Kelly and Postle, the paper of Bonamy et al., arXiv:2407.19026 and the preprint arXiv:2609.14525 (3.69507^k; abstract only, not used).
* Three web searches: the problem statement on Fan Chung's pages and general Ramsey papers; no partial result of this kind.
* GitHub (`ops/ghprior.sh`, `ops/ghtree.py`, code search): the project lefttosolve2/open-math-agents has reductions of the problem in Lean. The files `reductions/Erdos87.erdos_87.parts.i.R1.H2.R2.lean` and `proofs/…R1.H2.R2.H1.lean` contain the case of large cliques or few vertices. I had found that case on my own before the search; it is credited to them and only the explicit form is given. The other reductions there (integer form, parity, a constant-fraction split R5) prove nothing beyond that. The MATH-PROGRAMME entry 0087 is a description, with the remark of Wigderson.

## Sources read
* Kelly–Postle, arXiv:1911.02672v2: read for the first version; no longer used.
* Kelly–Postle, arXiv:1911.02661v2: introduction, overview and Section 3.
* Bonamy–Kelly–Nelson–Postle, arXiv:1803.01051v1: introduction with all statements.
* Gupta–Ndiaye–Norin–Wei, arXiv:2407.19026: only the statement with the constant 4e^{−0.14/e}. Kim–Liu, arXiv:2612.22375, and Chen–Fan–Wang, arXiv:2612.04894v2: only the abstracts.
* Kostochka–Stiebitz, Combinatorica 20 (2000), from the first author's page: introduction and the whole proof of the graph theorem (Section 2), which is the method of Theorem 4 here. I found the same removal argument before reading it; the credit was rewritten afterwards.
* Davies–Kang–Pirot–Sereni, arXiv:2003.14361: the statement of the theorem on bounded clique number. Bradshaw, arXiv:2608.06757: only the abstract.
* Not opened: Faudree–McKay (1993), quoted through the pages above.

## Review (27 December 2026)
A second Claude agent refereed the first version without knowing the opinion of its author. It found the proofs correct and these faults, all corrected:
* The first version had an explicit form of Theorem 1, for ε ≥ 0.62775 instead of 0.62776, with C ≤ 3.7993. The searches had missed arXiv:2612.22375 (C ≤ 3.546) and arXiv:2612.04894 (C ≤ 2.9711), which give more with the random colouring alone. That part, the density bound k + (k−2ω)/659 used for it, and its programs were removed.
* The first version said that Kelly and Postle have no explicit constant. Version 1 of arXiv:1911.02661 has 2.6·10^{−10}.
* Missing: the attribution of R(G) ≥ 2^{k/2−O(1)} to Wigderson (repositories MATH-PROGRAMME and lean-genius), arXiv:2003.14361 and arXiv:2608.06757.
* "Edge-minimal" in the proof of Theorem 1 had to be "minimal, in vertices and in edges".

## Doubts
* Theorems 1 and 2 are only as good as the two quoted theorems.
* Theorem 1 is a short combination of known results. I found no earlier statement of it.
* A referee may call Theorem 3 easy. It is, but I found no earlier statement, and it answers the second question for the graphs with few extra vertices for most k.

## What was tried and failed
* An explicit gain in Theorem 1 that is worth stating with the current bounds for C: not found. The cut between the two cases is at a clique number above k/2, where only the constant 2.6·10^{−10} is available.
* Question (ii) for all k and |V(G)| ≤ k+s: it needs R(k) ≤ c R(k−1) for all k, which is not known.
* An interpolation of Theorem 4 between ω ≤ k^{o(1)} (factor 2) and ω proportional to k: not found.

# Erdős Problem 87: Ramsey numbers of graphs with chromatic number k

Problem 87 asks whether every graph G with chromatic number k has R(G) > (1−ε)^k R(k) for large k, and whether even R(G) > c R(k). Both questions stay open. `PROOF.md` proves, by hand and with quoted theorems on list colouring and critical graphs:

* The random-colouring constant is never the truth: with C = limsup R(k)^{1/k} > √2, there is η > 0 with R(G) ≥ (√2/C + η)^k R(k) for all large k and all such G. η is not computed.
* If ω(G) ≤ k^{o(1)}, then R(G) ≥ 2^{(1−o(1))k} instead of 2^{k/2−O(1)}.
* For every s and θ there is c = 4^{−s/θ} such that, for all k outside a set of upper density at most θ, R(G) ≥ c R(k) for every G with chromatic number k and clique number at least k−s, in particular with at most k+s vertices.

That the first inequality holds when |V(G)| or ω(G) is within a small fraction of k was already in the public Lean project open-math-agents; an explicit form is included with that credit.

`sh run_all.sh` takes a few seconds (Python 3 with networkx and mpmath; set `PYTHON` to choose the interpreter) and exits with an error if a check fails or an altered copy is accepted. The programs repeat finite cases of the elementary steps and the quoted decimals. They do not replace the proof. `NOTES.md` lists searches, sources, failed attempts, the review and doubts.

**Use of AI.** Claude Opus 5.6 in Claude Code wrote the proof, the code and the text at the request of Daniel Seijo. No human mathematician has checked them.

**Statement.** Let χ(G) = k, let ω be the clique number of G, and C = limsup R(k)^{1/k}, so √2 ≤ C < 4. Partial results; both questions of #87 stay open.

1. If C > √2, there is η > 0 with R(G) ≥ (√2/C + η)^k R(k) for all large k and every G with χ(G) = k. So the first inequality holds for some ε smaller than 1−√2/C, whatever the value of C > √2.
2. For large k and ω ≥ 2, R(G) ≥ 2^{(1−δ)k−√k−4} with δ = 102 √(ln ω/ln k). So graphs with ω ≤ k^{o(1)} have R(G) ≥ 2^{(1−o(1))k}, and the first inequality holds for them for every fixed ε > 1−2/C.
3. (Second question.) Let s ≥ 1 and 0 < θ < 1. For every K, all but at most θK of the k ≤ K satisfy: R(G) ≥ 4^{−s/θ} R(k) for every G with χ(G) = k and ω ≥ k−s, in particular for every such G with at most k+s vertices.

**Known.** A random colouring gives R(G) ≥ 2^{k/2−O(1)} (a remark attributed to Yuval Wigderson), which is the first inequality for every ε > 1−√2/C. [Your report](https://erdosproblemaday.com/report/87) has this with C ≤ 3.7993 (Gupta, Ndiaye, Norin and Wei, arXiv:2407.19026), that is ε > 0.6278. Two preprints of December 2026 improve this at once: C ≤ 3.546 (Kim and Liu, arXiv:2612.22375) gives ε > 0.6012, and C ≤ 2.9711 (Chen, Fan and Wang, arXiv:2612.04894v2, computer-assisted) gives ε > 0.5241. In item 2 the same three bounds give ε > 0.4736, 0.4360 and 0.3269. I did not check these preprints; the statements above do not depend on them. The report notes that edge density alone cannot improve the base √2, because of K_{k−3} ∨ C_5. The first inequality is also known when ω ≥ (1−x)k or |V(G)| ≤ (1+x)k for some x = x(ε) > 0: this is in the Lean project [open-math-agents](https://github.com/lefttosolve2/open-math-agents) (Falcury, Cameron-Lyons, December 2026). The four earlier submissions here are finite bounds for χ = 5 and 6.

**What this adds.** Item 1 shows that the constant √2/C of the random colouring is never the truth when C > √2. The gain η is very small and is not computed. Item 2 squares the bound for graphs with small cliques; it is better than 2^{k/2} only for ω < k^{1/41616}, and the constant 102 is not optimised. Item 3 covers, for most k, the family K_{k−3} ∨ C_5 (its member for k = 4 is the Faudree–McKay counterexample to R(G) ≥ R(k)) and all line graphs of simple graphs. If C ≤ 2, then for every fixed ε and large k a counterexample to the first question must have clique number between k^c and (1−c)k, with c = c(ε) > 0.

**Method.**

*Large cliques.* Expand R(k,k) with the Erdős–Szekeres recursion and stop when both arguments are at most ω. Counting the remaining terms gives R(k) ≤ 2·binom(2k−ω−1, k−1)·R(ω). Since ω ≥ 2k−|V(G)|, this gives R(k) ≤ 2·binom(|V(G)|−1, k−1)·R(G).

*Item 1.* If ω ≥ (1−x)k with a small x, use the previous bound. If not, a k-critical subgraph has average degree at least (1+c)k by a theorem of Kelly and Postle ([arXiv:1911.02661](https://arxiv.org/abs/1911.02661)), and the first moment gains a constant factor in the exponent.

*Item 2.* I prove: if G is critical for lists of size k and k is large, its average degree is at least 2(1−δ)k − 2√k − 4. Let S be the set of vertices of degree at most k². For nonempty S' ⊆ S, colour G − S' first. A vertex v of S' keeps at least d'(v) − (d(v)−k) colours, where d'(v) is its degree in S'. The local theorem of Bonamy, Kelly, Nelson and Postle ([arXiv:1803.01051](https://arxiv.org/abs/1803.01051)) would colour S' if every d'(v) were large. So S can be removed one vertex at a time, each with few remaining neighbours, which bounds the edges inside S. The other edges at S go to the few vertices of large degree, and counting them gives the result.

*Item 3.* The product of R(k)/R(k−s) over k ≤ K telescopes and is at most 4^{sK}, so few factors exceed 4^{s/θ}. For the other k, R(G) ≥ R(k−s) is enough.

**How to check.** `PROOF.md` has complete proofs, by hand, from the two quoted theorems. `sh run_all.sh` takes a few seconds: it repeats finite cases of the elementary steps with exact arithmetic and the quoted decimals with intervals. Five altered copies must be rejected.

**What is not ours.** The two theorems on colouring and critical graphs, and the bounds for R(k), are quoted. The proof in item 2 is the method of Kostochka and Stiebitz ([Combinatorica 2000](https://kostochk.web.illinois.edu/docs/2000/jctb2000Sti.pdf)): they proved 2k−o(k) for fixed ω, which gives item 2 for fixed ω at once, and the range ω ≤ k^{o(1)} comes from putting the later theorem of Bonamy et al. into their argument. The case of large cliques was known without the binomial form, as said above.

**Status.** Proof by hand, not refereed and not formalised. Claude Opus 5.6 in Claude Code wrote the proof, code and text at the request of Daniel Seijo; no human mathematician has checked it. The size of k is not explicit. Item 3 is easy and does not say which k are exceptional.

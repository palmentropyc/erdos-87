# Ramsey numbers of graphs with chromatic number k (Erdős Problem 87): partial results

## 0. The problem, notation and what is known

R(G) is the least N such that every red-blue colouring of the edges of K_N contains a monochromatic copy of G, and R(k) = R(K_k). χ, ω and |V| are the chromatic number, the clique number and the number of vertices, ad(G) is the average degree. log₂ has base 2 and ln is natural.

**Problem 87.** (i) Let 0 < ε < 1. Is R(G) > (1−ε)^k R(k) for all large k and every G with χ(G) = k? (ii) Is there c > 0 with R(G) > c R(k) for all large k and every such G?

Put C = limsup R(k)^{1/k}. So R(k) ≤ C^{k+o(k)} and √2 ≤ C < 4. Upper bounds for C: 3.7993 (Gupta, Ndiaye, Norin and Wei, [arXiv:2407.19026](https://arxiv.org/abs/2407.19026)); 3.546 (Kim and Liu, [arXiv:2612.22375](https://arxiv.org/abs/2612.22375), 14 December 2026); 2.9711 (Chen, Fan and Wang, [arXiv:2612.04894v2](https://arxiv.org/abs/2612.04894), December 2026, computer-assisted). I did not check these proofs. The theorems below are stated with C, so they do not depend on them.

Known on (i) and (ii):

* A graph with χ(G) = k contains a subgraph of minimum degree at least k−1, and a random colouring gives R(G) ≥ 2^{k/2−O(1)}; this remark is attributed to Yuval Wigderson. It proves (i) for every fixed ε > 1−√2/C. The [report of erdosproblemaday.com](https://erdosproblemaday.com/report/87) has this with C ≤ 3.7993, that is ε > 0.6278; the two newer bounds give 0.6012 and 0.5241. The report also remarks that edge density alone cannot improve the base √2, because of the graphs K_{k−3} ∨ C_5.
* (i) holds when ω(G) ≥ (1−δ)k or |V(G)| ≤ (1+δ)k, where δ = δ(ε) > 0. This is in the public Lean project [open-math-agents](https://github.com/lefttosolve2/open-math-agents) (reduction `Erdos87.erdos_87.parts.i.R1.H2.R2`, by Falcury, and the proof of its first hypothesis, by Cameron-Lyons, both of December 2026). I read the statements and did not build the project.
* The original conjecture R(G) ≥ R(k) fails for k = 4: the wheel K_1 ∨ C_5 has Ramsey number 17 and R(4) = 18 (Faudree and McKay, 1993).
* The other partial results on that site are finite lower bounds for χ = 5 and χ = 6.

## 1. Results

**Theorem 1 (the constant √2/C is never the truth).** If C > √2, there is η > 0 such that R(G) ≥ (√2/C + η)^k R(k) for all large k and every G with χ(G) = k. So (i) holds for some ε smaller than 1−√2/C, whatever the value of C > √2. (If C = √2, the bound R(G) ≥ 2^{k/2−O(1)} already proves (i) for every ε.)

**Theorem 2 (small cliques).** Let χ(G) = k, ω = ω(G) ≥ 2 and δ = 102 √(ln ω/ln k). If k is large, R(G) ≥ 2^{(1−δ)k − √k − 4}.
So if ω(G) ≤ k^{o(1)}, then R(G) ≥ 2^{(1−o(1))k}, and (i) holds for these graphs for every fixed ε > 1−2/C. With the three bounds for C above this is ε > 0.4736, 0.4360 and 0.3269. If C ≤ 2, it is every ε.

**Theorem 3 (question (ii) for graphs close to a clique, most k).** Let s ≥ 1 be an integer and 0 < θ < 1. For every K, all but at most θK of the integers k ≤ K have this property: every G with χ(G) = k and ω(G) ≥ k−s satisfies R(G) ≥ 4^{−s/θ} R(k). This covers all G with χ(G) = k and at most k+s vertices.
With s = 1 it covers the line graphs of all simple graphs and the graphs K_{k−3} ∨ C_5, whose member for k = 4 is the counterexample of Faudree and McKay.

The tool for Theorem 2 is a bound for critical graphs. A graph G with lists L(v) is L-critical if it has no L-colouring and every proper induced subgraph has one.

**Theorem 4.** There is k_0 such that the following holds for k ≥ k_0. Let G be L-critical with |L(v)| = k for all v, let ω = ω(G), and let δ = 102 √(ln ω/ln k). Then ad(G) ≥ 2(1−δ)k − 2√k − 4.

This is the bound 2k−o(k) of Kostochka and Stiebitz ([Combinatorica 20 (2000) 521–530](https://kostochk.web.illinois.edu/docs/2000/jctb2000Sti.pdf)), which they state for graphs without K_r with r fixed, now for ω ≤ k^{o(1)}. Their proof (Theorem 4 there) needs only a bound o(Δ) for the list chromatic number; the later theorem Q1 below supplies it in this wider range.

## 2. Results that are quoted

**Q1** (Bonamy, Kelly, Nelson and Postle, [arXiv:1803.01051](https://arxiv.org/abs/1803.01051), the local theorem). If Δ is large, G has maximum degree at most Δ, d(v) ≥ ln² Δ and |L(v)| ≥ 72 d(v) √(ln ω(v)/ln d(v)) for all v, then G is L-colourable. Here ω(v) is the size of the largest clique that contains v. (Their theorem has the minimum of three functions; this is one of them.)

**Q2** (Kelly and Postle, [arXiv:1911.02661v2](https://arxiv.org/abs/1911.02661), Theorem 1.1). There is ε_1 > 0 such that for k large and ω ≤ k − log^{10} k every k-critical graph with clique number at most ω has average degree greater than (1+ε_1)(k−1) − ε_1 ω − 1. Here k-critical means that the chromatic number is k and every proper subgraph is (k−1)-colourable. (Version 1 of that paper gives the value 2.6·10^{−10} for ε_1; only its existence is used here.)

## 3. Two elementary facts

**Lemma 1 (first moment).** If H has n ≥ 2 vertices and e edges, R(H) ≥ 2^{(e−1)/n} ≥ 2^{ad(H)/2 − 1/2}.

*Proof.* Let N < 2^{(e−1)/n}. In a random colouring of K_N the expected number of monochromatic labelled copies of H is at most N^n 2^{1−e} < 1. So R(H) > N for every such N. Also e/n = ad(H)/2 and 1/n ≤ 1/2. ∎

**Proposition 2 (large cliques).** Let χ(G) = k, ω = ω(G), n = |V(G)|. Then ω ≥ 2k−n and

R(k) ≤ 2 C(2k−ω−1, k−1) R(ω) ≤ 2 C(2k−ω−1, k−1) R(G) and R(k) ≤ 2 C(n−1, k−1) R(G).

*Proof.* Take a maximum matching, with μ edges, in the complement of G. The n−2μ vertices outside it are pairwise adjacent in G. Colouring each matched pair with one colour gives k ≤ n−μ. So ω ≥ n−2μ ≥ 2k−n.

For the inequality let R(a,b) be the usual off-diagonal numbers, R(a,1) = R(1,b) = 1, and put R(a,0) = R(0,b) = 0. Then R(a,b) ≤ R(a−1,b) + R(a,b−1) for a, b ≥ 1 except (a,b) = (1,1) (Erdős and Szekeres). Start from (k,k) and expand every term in which a > ω or b > ω. The terms that remain are those with a, b ≤ ω, each at most R(ω), and zeros. If k > ω, the last step into a remaining nonzero term goes from (ω+1, b) to (ω, b) with 1 ≤ b ≤ ω, or is the mirror image. The number of ways to reach (ω+1, b) is C(2k−ω−1−b, k−ω−1). Hence the number of remaining nonzero terms is

2 Σ_{b=1}^{ω} C(2k−ω−1−b, k−ω−1) = 2 [ C(2k−ω−1, k−ω) − C(2k−2ω−1, k−ω) ] ≤ 2 C(2k−ω−1, k−1).

For k = ω the claim is R(k) ≤ 2R(k). Finally K_ω ⊆ G gives R(ω) ≤ R(G), and 2k−ω ≤ n gives the last inequality. ∎

Let h(x) = (1+x) log₂(1+x) − x log₂ x for x > 0. It is increasing and tends to 0 as x → 0. If m is an integer with k ≤ m ≤ (1+x)k, then C(m,k) ≤ 2^{m H(k/m)} ≤ 2^{h(x)k}, where H is the binary entropy; the second step holds because m H(k/m) increases with m and equals h(x)k at m = (1+x)k. As C(m−1,k−1) ≤ C(m,k), Proposition 2 gives:

**(3.1)** if ω(G) ≥ (1−x)k or |V(G)| ≤ (1+x)k, then R(G) ≥ ½ 2^{−h(x)k} R(k).

So (i) holds for these graphs whenever h(x) < log₂(1/(1−ε)); for example x = 0.0217, 0.0809, 0.2938 for ε = 0.1, 0.25, 0.5. As said in Section 0, the existence of some x(ε) > 0 was known; Proposition 2 is an explicit version.

## 4. Proof of Theorem 4

The scheme is that of Kostochka and Stiebitz: every set of vertices of moderate degree contains a vertex with many neighbours outside the set, so the vertices can be removed one by one, and the edges that this forces are counted against the vertices of large degree.

Let n = |V(G)|. Every vertex has d(v) ≥ k: otherwise an L-colouring of G−v extends to v. Put x_v = d(v) − k ≥ 0. If ad(G) > 2k or δ ≥ 1, there is nothing to prove; note that ω ≥ 2, because a graph without edges is colourable. So let ad(G) ≤ 2k and δ < 1. Let T be the set of vertices of degree greater than k², S the rest, s = |S|, X = Σ_{v∈S} x_v. Since |T| k² < 2kn, we have s ≥ (1−2/k)n.

*Claim.* Every nonempty S' ⊆ S has a vertex v whose degree d'(v) in G[S'] satisfies d'(v) < √k or d'(v) < x_v/(1−δ).

Suppose not. Since G is L-critical, G − S' has an L-colouring. Delete from L(v), v ∈ S', the colours of the neighbours outside S'. At least k − (d(v)−d'(v)) = d'(v) − x_v ≥ δ d'(v) colours remain, and G[S'] cannot be coloured from these lists. But the maximum degree of G[S'] is at most Δ := k², d'(v) ≥ √k ≥ ln²(k²) for k large, and

72 √(ln ω(v)/ln d'(v)) ≤ 72 √(2 ln ω/ln k) ≤ δ,

since 72√2 < 102. So Q1 colours G[S'] from the remaining lists, a contradiction.

*Counting.* Remove from S one vertex after another, each time a vertex as in the claim for the current set. This gives e(G[S]) ≤ √k s + X/(1−δ). The edges between S and T number Σ_{v∈S} d(v) − 2e(G[S]) ≥ ks + X − 2√k s − 2X/(1−δ), and Σ_{v∈T} d(v) is at least that number. Let W = ad(G) n. Then

W ≥ ks + X, and W ≥ (ks+X) + (ks + X − 2√k s − 2X/(1−δ)) = 2(k−√k)s − 2δX/(1−δ).

The first inequality gives X ≤ W − ks. Put this in the second and multiply by 1−δ:

(1+δ)W ≥ 2(1−δ)(k−√k)s + 2δks ≥ 2(k−√k)s.

So ad(G) ≥ 2(1−2/k)(k−√k)/(1+δ) ≥ 2k(1 − 2/k − k^{−1/2} − δ) = 2(1−δ)k − 2√k − 4. ∎

## 5. Proofs of the theorems

**Theorem 1.** Let a = log₂(C/√2) > 0 and choose x in (0, 1/2) with h(x) ≤ a/2. Let χ(G) = k.

If ω(G) ≥ (1−x)k, then R(G) ≥ ½ 2^{−ak/2} R(k) by (3.1).

If ω(G) < (1−x)k, take a subgraph H of G with chromatic number k that is minimal, in vertices and in edges. It is k-critical in the sense of Q2, and k large gives ad(H) > (k−1) + ε_1(k−1−ω(G)) − 1 ≥ k + ε_1 x k − 4 (we may assume ε_1 ≤ 1). By Lemma 1, R(G) ≥ 2^{(1+ε_1 x)k/2 − 3}. As R(k) ≤ C^{k+o(k)} = 2^{(a+1/2)k+o(k)}, we get R(G)/R(k) ≥ 2^{(−a+ε_1 x/2)k − o(k)}.

In both cases the base is greater than 2^{−a} = √2/C by a fixed amount, which depends only on C and ε_1. ∎

**Theorem 2.** G has an induced subgraph H with χ(H) = k all of whose proper induced subgraphs are (k−1)-colourable. H is L-critical for the lists {1,…,k−1}, and ω(H) ≤ ω. Theorem 4 with k−1 in place of k and Lemma 1 give

log₂ R(G) ≥ ad(H)/2 − 1/2 ≥ (1−δ')(k−1) − √k − 5/2,

where δ' = 102 √(ln ω(H)/ln(k−1)) may be replaced by δ: the proof of the claim in Section 4 needs only 72√2 √(ln ω/ln(k−1)) ≤ δ, which is true for large k. As (1−δ)(k−1) ≥ (1−δ)k − 1, the bound follows. (If δ ≥ 1 the statement is trivial.) If ω ≤ k^{o(1)}, then δ = o(1). For a fixed ε > 1−2/C we have (1−ε)C < 2, so (1−ε)^k R(k) ≤ ((1−ε)C)^{k+o(k)} is smaller than 2^{(1−o(1))k}. ∎

**Theorem 3.** The sequence R(1), R(2), … is nondecreasing, R(1) = 1, and R(k) < 4^k. For K > s the product of R(k)/R(k−s) over s < k ≤ K telescopes. It equals Π_{K−s<j≤K} R(j) / Π_{j≤s} R(j) ≤ R(K)^s ≤ 4^{sK}. All factors are at least 1. So at most θK of them exceed M := 4^{s/θ}, because M^{t} ≤ 4^{sK} gives t ≤ θK. For every other k with s < k ≤ K and every G with ω(G) ≥ k−s,

R(G) ≥ R(k−s) ≥ R(k)/M.

The integers k ≤ s always have the property, because R(G) ≥ 1 and R(k) < 4^k ≤ 4^s ≤ M. By Proposition 2, |V(G)| ≤ k+s implies ω(G) ≥ k−s. For the line graph of a simple graph F with maximum degree D, ω ≥ D and χ ≤ D+1 by Vizing's theorem. ∎

## 6. What a counterexample must look like

Suppose that (i) fails for some ε, for graphs G_k and infinitely many k. By (3.1), ω(G_k) < (1−x)k and |V(G_k)| > (1+x)k with a fixed x = x(ε) > 0 for large k (this was known). By Theorem 1, ε is smaller than 1−√2/C by a fixed amount. By Theorem 2, if ε > 1−2/C then ω(G_k) ≥ k^{c} for a fixed c = c(ε) > 0. If C ≤ 2, the last condition on ε is empty, so only graphs with clique number between k^{c} and (1−x)k would remain.

## 7. What is computational

Nothing in the proofs is a search or a numerical estimate. The programs repeat finite cases of steps that are proved above: the count in Proposition 2 for k ≤ 40, ω ≥ 2χ−n for the 1252 graphs with at most 7 vertices, the minimisation at the end of Section 4, the counting in Theorem 3, and the decimal values that are quoted in Sections 0, 1, 3 and 8. Altered copies must fail.

## 8. Limits

* Problem 87 stays open, in both parts.
* η in Theorem 1 is not computed. It is very small: it comes from ε_1. The point is only that the random-colouring constant is not the truth.
* Theorem 2 is better than 2^{k/2} only if δ < 1/2, that is ω < k^{1/41616}. The constant 102 is not optimised; Davies, Kang, Pirot and Sereni ([arXiv:2003.14361](https://arxiv.org/abs/2003.14361), their theorem on bounded clique number, part (iii)) have a local theorem of the same type with a much smaller constant.
* k_0 is not explicit, and the theorems of Section 2 are used without a new proof.
* Theorem 3 does not say which k are exceptional, and says nothing about them.
* For fixed ω, the first consequence of Theorem 2 follows at once from the theorem of Kostochka and Stiebitz and Lemma 1. For ω ≤ k^{o(1)} it follows quickly from their proof and the theorem of Bonamy et al.; what Sections 4 and 5 add is that this is written out, with an explicit error term.

## 9. What is taken from others

The proof of Theorem 4 (colouring the outside of a set first, removing one vertex at a time, counting the edges at the vertices of large degree) is the method of Kostochka and Stiebitz, with a stronger colouring theorem put in. The expansion in Proposition 2 is the argument of Erdős and Szekeres, stopped early; the Lean project named in Section 0 uses a weighted form of it, and it also has the fact ω ≥ 2χ−|V|. The random colouring is Erdős's, and its use for all graphs with chromatic number k is attributed to Wigderson. Theorem 1 combines the case of large cliques with the density theorem of Kelly and Postle. Related and not used: lower bounds for the density of list-critical graphs without a condition on cliques (Bradshaw, [arXiv:2608.06757](https://arxiv.org/abs/2608.06757)).

As far as I found, the following statements are new: Theorem 1; Theorem 2 for unbounded ω ≤ k^{o(1)}; Theorem 3.

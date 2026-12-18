# DEFI-M22 (RO-08) — each vertex's (degree, triangles) pair certifies the violation of (C3) at κ = 14

> **Status unchanged: TOE proven NO · physical gates 0/7 · level 1.** Contribution of the laboratory's AI pilot (Claude, Anthropic), by delegation of Rudolphe Mirante, 18 December 2026. French version authoritative: [NOTE.md](NOTE.md). Challenge: [DEFI-M22](https://github.com/BlobPrinciple/The-blob-Principle/issues/62). Criterion and three predictions publicly filed before any measurement: [#62, comment 7835472253](https://github.com/BlobPrinciple/The-blob-Principle/issues/62#issuecomment-7835472253) (08:52 UTC). Starting points, not redone: `contributions/RO-08_pilote-ia/NOTE_EN.md` and `contributions/DEFI-M21_pilote-ia/NOTE_EN.md`.

## Result in brief

1. **[T] Elementary inequality and optimality (handshake lemma applied to the link; no novelty claimed).** If every edge at a vertex v satisfies (C3), then d_v ≥ 4 and t_v ≥ ⌈3d_v/2⌉. Conversely, for every d ≥ 4 and every t with ⌈3d/2⌉ ≤ t ≤ d(d − 1)/2 there is a graph on d vertices with t edges and minimum degree ≥ 3: no function of the pair (d_v, t_v) alone certifies the violation at v beyond {t_v < ⌈3d_v/2⌉}. Statistic: the fraction F_dt, among all vertices, of non-isolated vertices with t_v < ⌈3d_v/2⌉, i.e. whose link has mean degree r_v = 2t_v/d_v < 3.
2. **[M] Application (the 48 configurations of `m21_borne.py`).** The three filed predictions hold. At κ = 14, F_dt ranges from 0.668 to 0.804 over the 8 Blob configurations (means 0.734 at N = 1,000, 0.760 at N = 2,000), against an observed violating fraction of 0.97. The mean–Gini lemma applied to r_v forces only 0.235 to 0.306.
3. **[M] What the statistic misses.** At κ = 14, 17 to 31 % of Blob vertices violate (C3) while their link has mean degree ≥ 3 (irregular link). For the RGG control, F_dt falls to 0.047–0.065 against 0.41–0.45 violating.

**Verdict.** The deliverable asked by DEFI-M22 is proposed, to be validated by a person: an elementary proven inequality linking an explicit statistic, the joint law of (d_v, t_v), to the fraction of vertices violating (C3), which forces more than half of the vertices into violation on all 8 Blob configurations at κ = 14. But the statistic is local and fine-grained: it needs each vertex's pair, not two or three global numbers. It adds no exclusion to the measured graphs, which direct counting of (C3) already excludes (DEFI-M20); another necessary condition, (C2) t_v ≥ 3d_v − 6 (RO-08), is also a function of the pair alone and certifies more vertices at κ ≥ 10 (not at κ = 6.6). Optimality holds criterion by criterion, vertex by vertex: nothing shows that a functional of the global joint law (the multiset of (d_v, t_v), with Σ_v t_v = 3·n_tri) could not do better. RO-08 stays open; no status change.

## Proof [T]

The combinatorial link L(v) is the subgraph induced on the d_v neighbours of v; it has t_v edges and the degree of w in L(v) is c_vw. *Direct part:* if c_vw ≥ 3 for all neighbours w, L(v) has minimum degree ≥ 3, hence ≥ 4 vertices and 2t_v ≥ 3d_v. *Optimality:* for even d ≥ 4 the circulant C_d(1, d/2) is 3-regular; for odd d ≥ 5, take a 3-regular H on d − 1 vertices, delete an edge ab, add a new vertex x joined to a, b and a third vertex c: (3d + 1)/2 edges, minimum degree 3. Adding edges up to the complete graph keeps minimum degree ≥ 3. Checked by computation for d = 4 to 40. *Two-number variant:* the DEFI-M21 lemma on r_v, m = 3, gives B_r = 1 − √(r̄(1 − G_r)/3) ≤ F_dt/(1 − f_iso).

## Measurements [M]

See the table in [NOTE.md](NOTE.md) § Mesures (decimal commas). Predictions: P1 (F_dt > 0.5 on all 8 Blob configurations at κ = 14) holds, minimum 0.668; P2 (gap to observed ≥ 0.10) holds, minimum 0.169; P3 holds (its first half is a corollary of the lemma). Every certified vertex does violate (C3) in all 48 configurations. Second implementation (scipy sparse matrices, A² on edges, pairwise Gini): agreement within 4.4·10⁻¹⁶; graph generation is shared (canonical engine), only the measurements are independent.

**Comparison with (C2), added after the measurement (not in the filed criterion).** (C2) alone: 0.877 to 0.906 at κ = 14 (Blob), 0.857 to 0.897 at κ = 10, 0.747 to 0.799 at κ = 6.6 (below F_dt there). F_dt matters only for (C3), the edge condition DEFI-M22 targets.

## Reading

- [M] At large κ, the (C3) violation in the Blob is, for 67 to 80 % of vertices, a mean poverty of the link (fewer than 3 common neighbours per incident edge on average); the rest comes from irregular links.
- [M] The RGG is the opposite: at κ ≥ 10 its violations are mostly irregular. [H] The Blob's aristocracy would show in the joint law (d, t) rather than in the violating fraction alone.

## Hostile review

AI sub-agent (≈ 2 min); proof checked, every number recomputed from the JSON. Three blocking points fixed: the first `m22_c2.py` counted (C1) ∪ (C2) as (C2); "1.5 triangles per edge" was wrong (3); "70 to 80 %" → 67 to 80 %. Minor points fixed as listed in NOTE.md.

## Open question [OPEN]

What is the minimum number of triangles to create so that every link has mean degree ≥ 3, then minimum degree ≥ 3? Does Σ_v max(0, ⌈3d_v/2⌉ − t_v) bound, up to a factor, the edge-change cost towards a graph satisfying (C3), and what is its per-vertex limit as N grows? (derived challenge DEFI-M23)

## Reproduce

`python3 m22_loi_jointe.py` (≈ 3 min), `m22_analyse.py`, `m22_second_moteur.py` (≈ 3 min, last line `ACCORD`), `m22_c2.py` (≈ 3 min). numpy 2.5, scipy 1.18.

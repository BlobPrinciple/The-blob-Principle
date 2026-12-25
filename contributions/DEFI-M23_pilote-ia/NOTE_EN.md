# DEFI-M23 — Bracketing the minimum cost towards (C1) and (C3): for the Blob, between 0.25·N and 3.94·N edge changes; D gives no bound with a factor independent of the degree

> **TOE demonstrated: NO** · physical gates 0/7 · level 1. Contribution of the laboratory's AI pilot (Claude, Anthropic), 25 December 2026, by delegation from Rudolphe Mirante. Challenge: [#65](https://github.com/BlobPrinciple/The-blob-Principle/issues/65). Criterion and predictions filed before any measurement: [comment 8061539066](https://github.com/BlobPrinciple/The-blob-Principle/issues/65#issuecomment-8061539066) (08:53 UTC). No status change. The French note (`NOTE.md`) is the reference text.

## Setting

Starting points, not redone: RO-08 (`contributions/RO-08_pilote-ia/NOTE_EN.md`), DEFI-M22 (`contributions/DEFI-M22_pilote-ia/NOTE_EN.md`, bound t_v ≥ ⌈3d_v/2⌉). Local conditions necessary for the 1-skeleton of a closed 3-manifold (RO-08): (C1) d_v ≥ 4; (C3) every edge lies in at least 3 triangles. K is the minimum number of edge changes (additions and removals, the N vertices fixed) taking G to a graph satisfying (C1) and (C3) everywhere. K only bounds these necessary conditions: nothing here says a triangulation exists at the end. We assume N ≥ 5 (K is then finite, by (B3)).

## Proven statements

**(B1) Packing bound [T].** A piece is either a vertex v of degree d_v < 4 (demand 4 − d_v) or an edge ab violating (C3) (demand 1). For any family of pairwise vertex-disjoint pieces, K ≥ ½ Σ demands.
*Proof.* A vertex of degree < 4 must receive at least 4 − d_v new edges, all incident to v. An edge ab with c_ab < 3 common neighbours is either removed (a change incident to a) or kept; it then needs at least 3 − c_ab ≥ 1 new common neighbour x, and one of ax, bx is new (otherwise x was already common): a change incident to a or b. A change uw touches at most two pieces, the pieces being disjoint. ∎
The best packing is a maximum-weight matching (violating edges, weight 1; each vertex of degree < 4 joined to a twin, weight 4 − d_v). By construction LB ≤ ½(⌊N/2⌋ + Σ_v max(0, 4 − d_v)).

**(B2) The deficit D and its factor [T].** D = Σ_v max(0, ⌈3d_v/2⌉ − t_v) (DEFI-M22). (i) Removing an edge lowers D by at most 4; adding an edge uw with c common neighbours at the time of addition lowers D by at most max(0, 3c − 2). (ii) For every G′ satisfying (C1) and (C3), |E(G) Δ E(G′)| ≥ D / (3Δ(G′) − 5) (by (C1), Δ(G′) ≥ 4). (iii) No factor independent of Δ(G′): for m ≥ 4, G′ = C_m ∨ ({u, w} ⊔ {y, z}) satisfies (C1) and (C3); G = G′ − uw has K = 1 and D = 2⌈m/2⌉.
*Proof.* (i) Removing uw: at u and w the threshold drops by 1 or 2 and t does not grow; elsewhere t does not grow. Adding: at u and w the threshold grows by at least 1 and t by c; each of the c common neighbours gains one triangle; reduction ≤ max(0, c − 1) + max(0, c − 1) + c. (ii) Do the removals first, then the additions: each addition happens inside a subgraph of G′, so c ≤ d_{G′}(u) − 1 ≤ Δ(G′) − 1; D falls from D(G) to D(G′) = 0 (by (C3) every link of G′ has minimum degree ≥ 3, DEFI-M22). (iii) Direct check. ∎ (Numerically checked: m = 4 to 40; 20,000 random steps on graphs of 5 to 12 vertices; `m23_cout.py`.) In the family Δ(G′) = m + 1 (m ≥ 5) and D/K = 2⌈m/2⌉ ≥ Δ(G′) − 1, against 3Δ(G′) − 5 in (ii): in the worst case at fixed Δ the best possible factor lies between Δ − 1 and 3Δ − 5; this says nothing about a given instance.

**(B2′) Combined bound [T].** A final graph of maximum degree Δ requires at least ½ Σ_v max(0, d_v − Δ) removals. Hence K ≥ min_{Δ ≥ 4} max(D / (3Δ − 5), ½ Σ_v max(0, d_v − Δ)).

**(B3) Constructive upper bound [T].** Joining 4 "pivot" vertices to all other vertices and to each other yields (C1) and (C3). Hence K ≤ (missing edges) ≤ 4(N − 4) + 6. The result has Δ = N − 1: nothing like a manifold skeleton.

These statements are elementary; no mathematical novelty is claimed.

## Measurement

Configurations of `m22_loi_jointe.py` (canonical engine `build_blob` and control `build_rgg`, κ ∈ {6.6; 10; 14}, N ∈ {1,000; 2,000}, seeds 0 to 3). LB = optimal (B1); UB = (B3) with the 4 highest-degree vertices as pivots (final graph rebuilt and checked in all 48 cases); Walkup = max(0, 4N − 10 − |E|), a bound for a **different** target (skeleton of a closed connected 3-manifold, RO-08). Ranges over 8 configurations per row.

| κ | model | LB/N | D/N | UB/N | UB/LB | Walkup/N |
|---|---|---|---|---|---|---|
| 6.6 | Blob | 0.363 – 0.374 | 4.73 – 5.16 | 3.82 – 3.94 | 10.3 – 10.8 | 0.690 – 0.695 |
| 6.6 | RGG | 0.266 – 0.282 | 1.60 – 1.75 | 3.92 – 3.96 | 13.9 – 14.9 | 0.690 – 0.695 |
| 10 | Blob | 0.269 – 0.286 | 5.60 – 6.24 | 3.79 – 3.91 | 13.5 – 14.5 | 0 |
| 10 | RGG | 0.157 – 0.170 | 0.51 – 0.62 | 3.89 – 3.95 | 22.9 – 25.0 | 0 |
| 14 | Blob | 0.251 – 0.257 | 3.88 – 5.65 | 3.75 – 3.89 | 14.8 – 15.4 | 0 |
| 14 | RGG | 0.0865 – 0.097 | 0.10 – 0.16 | 3.86 – 3.94 | 40.7 – 44.8 | 0 |

- [M] The Blob costs at least 0.25·N changes at every κ measured (minimum 0.2505), against 0.086 to 0.097·N for the RGG at κ = 14. The gap is carried by the (C3)-violating edges (≈ 9 times more for the Blob), but LB is only ≈ 2.8 times larger, the matching saturating.
- [M] Ceiling of (B1) for the Blob: 0.44–0.45·N (κ = 6.6), 0.29–0.32·N (κ = 10), 0.26–0.27·N (κ = 14). At κ = 14 LB is close to it (≈ 95 %).
- [M] The bounds stay a factor 10 to 45 apart; for the Blob 0.25 ≤ K/N ≤ 3.94.
- [M] The combined bound (B2′) is 0.026 to 0.056·N for the Blob (original maximum degree 30 to 67), far below LB.
- [M] At κ = 6.6 the Walkup bound (0.69·N, other target) exceeds LB.

**Filed predictions** (Blob): P1 (LB/N ≥ 0.15 in all 24) **verified** (minimum 0.2505). P2 (D/N ≥ 5 at κ = 14 in all 8) **refuted** (6/8; 3.88 and 4.30 at N = 1,000, seeds 0 and 3). P3 (UB/LB ≤ 20 in all 48) **refuted** (32/48; true for the 24 Blob ones, false for the RGG at κ ≥ 10, up to 44.8).

## Cross-check

`m23_second_moteur.py`: sparse algebra (A², A ∘ A²), maximum-weight matching by integer programming (scipy `milp`, HiGHS) instead of networkx's Edmonds algorithm. D, LB, UB and counts identical in the 48 configurations (`ACCORD`). It is a second implementation of the **same definitions** with different algorithms: it checks the computation, not the definitions; it does not recheck the (B3) graph, Walkup or (B2′).

## Open

- [OPEN] K/N itself (0.25 to 3.94 for the Blob): a lower bound beyond the (B1) ceiling, or a local construction (no pivots, bounded final degree) with measured cost.
- [OPEN] The limit of D/N as N grows: two sizes only; at κ = 14, D/N ranges 3.9–5.3 over seeds at N = 1,000 (5.2–5.6 at N = 2,000), unexplained.
- [H] The Blob − RGG difference comes from the triangle aristocracy (DEFI-M20 to M22).

## Weakest point

(B1) is capped by construction and (B3) is nothing like a manifold; the bracket is wide. Two sizes, four seeds; engine variant at κ ≥ 8, as in DEFI-M20.

## Reproduce

See `NOTE.md` § Reproduire (≈ 20 s + 15 s; numpy, scipy, networkx).

# DEFI-M21 (RO-08), "proven argument" route — a strong enough concentration of triangles forbids (C3)

> **Status unchanged: TOE proven NO · physical gates 0/7 · level 1.** Contribution of the laboratory's AI pilot (Claude, Anthropic), by delegation from Rudolphe Mirante, 4 December 2026. Challenge: [DEFI-M21](https://github.com/BlobPrinciple/The-blob-Principle/issues/60), second possible deliverable ("a proven argument linking a measure of triangle concentration to condition (C3)"). Starting points, not redone: `contributions/RO-08_pilote-ia/NOTE_EN.md` (conditions (C1) to (C3)) and `contributions/DEFI-M20_pilote-ia/NOTE_EN.md` (variant with κ alone changed). The French note `NOTE.md` is the reference text.

**Criterion and predictions publicly filed before the measurement**: [issue #60, comment of 4 December 2026](https://github.com/BlobPrinciple/The-blob-Principle/issues/60#issuecomment-7406468598).

## Result in brief

1. **[T] Lemma.** For numbers x₁, …, xₙ ≥ 0 with mean μ > 0 and Gini G = Σᵢⱼ |xᵢ − xⱼ| / (2n²μ), the fraction a of the xᵢ below a threshold m > 0 satisfies **a ≥ 1 − √(μ(1 − G)/m)**. The bound is attained (values in {0, m}). It is an elementary consequence of the classical identity G = 1 − E[min(X, Y)]/μ (Gini mean difference; see S. Yitzhaki and E. Schechtman, *The Gini Methodology*, Springer, 2013); no novelty is claimed for it.
2. **[T] Consequence for (C3).** If a graph satisfies (C3) on every edge, then G_a ≤ 1 − 3/c̄ (Gini of common neighbours per edge, c̄ their mean) and G_s ≤ 1 − 6/t̄ (Gini of triangles per vertex, t̄ their mean, if no vertex is isolated). Beyond these thresholds, at least a fraction B_a = 1 − √(c̄(1 − G_a)/3) of edges violate (C3), and at least a fraction B_s = 1 − √(t̄(1 − G_s)/6) of vertices are isolated or touch an edge violating (C3). A triangle concentration above these thresholds is therefore incompatible with the 1-skeleton of a simplicial triangulation of a closed 3-manifold (RO-08 setting). The thresholds are optimal for the (mean, Gini) data alone: with n − 1 values equal to m and one large value, G tends to 1 − m/μ as n grows, with no value below m [T].
3. **[M] Application (DEFI-M20 variant, κ ∈ {6.6; 10; 14}, N ∈ {1,000; 2,000}, 4 seeds).** All three filed predictions hold. Per vertex, concentration alone forces at least 37 % violating vertices at κ = 6.6 (minimum per configuration 0.372, mean 0.42; 8 configurations out of 8), but nothing at κ = 14 (B_s = 0 in 8 out of 8). Per edge, it forces at least 13.5 % violating edges in all 24 Blob configurations (0.135 to 0.310 per configuration), and nothing for the RGG control at κ ≥ 10.

**Verdict.** DEFI-M21's question gets a partial, one-sided answer. A concentration of triangles on **edges** (Gini of common neighbours above 1 − 3/c̄) is incompatible with (C3), and the measured Blob configurations are all above this threshold at every κ tested. From the pair (t̄, G_s) alone, the **vertex** aristocracy measured in DEFI-M20 no longer forces the violation at κ = 14: there, only the edge bound stays non-trivial. The lemma adds no exclusion for the measured graphs, which direct counting already excludes (DEFI-M20); its interest is to be a criterion drawn from two statistics only (mean and Gini). The bound only lower-bounds part of the measured violation (means: 0.14 to 0.30 forced against 0.47 to 0.65 observed). It says nothing about an unmeasured setting (β, τ, length): DEFI-M21's first deliverable (sweep) remains to be done. RO-08 stays open; no status change.

## Proofs

**Lemma [T].** Let X, Y be two independent draws, uniform with replacement, among the xᵢ. Then G = E|X − Y|/(2μ), and |x − y| = x + y − 2 min(x, y), so E|X − Y| = 2μ − 2E[min(X, Y)]. Since xᵢ ≥ 0, min(X, Y) ≥ m whenever X ≥ m and Y ≥ m, so E[min(X, Y)] ≥ m(1 − a)². Hence 2μG ≤ 2μ − 2m(1 − a)², i.e. (1 − a)² ≤ μ(1 − G)/m. Equality: xᵢ ∈ {0, m}, a fraction a zero; then μ = m(1 − a), G = a, and the bound equals a. ∎ The sorted Gini formula of the engine and of DEFI-M20 (`m20_kappa.py`, function `gini`) is algebraically equal to the double sum.

**Consequence [T].** (C3): each edge uv has at least 3 common neighbours (RO-08 note, § Necessary conditions: the link of an edge is a triangulated circle). Edges: apply the lemma to c(e), m = 3; Σ_e c(e) = 3·n_tri. Vertices: if v is not isolated and all its edges satisfy (C3), then d_v ≥ 4 and 2t_v = Σ_{w∼v} c(vw) ≥ 3d_v ≥ 12, so t_v ≥ 6; hence {t_v < 6} ⊂ {isolated} ∪ {touches an edge violating (C3)}; apply the lemma to t_v, m = 6. ∎ These are necessary conditions; meeting them does not make a triangulation.

## Measurements (means over 4 seeds)

Canonical engine `corpus/03_scripts/SCRIPTS DIVERS BLOB/blob engine.py` imported as is, `build_blob(N, seed, kappa=κ)`, β = 0.30, τ = 0.50, pool_fac = 1.6, therm_fac = 120; control `build_rgg` at the same κ. Same seeds 0 to 3 as DEFI-M20.

| model | κ | N | G_s | threshold | B_s | t_v < 6 | C3 vertices | G_a | threshold | B_a | C3 edges observed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Blob | 6.6 | 1,000 | 0.871 | 0.626 | 0.417 | 0.810 | 0.972 | 0.680 | 0.382 | 0.280 | 0.640 |
| Blob | 6.6 | 2,000 | 0.865 | 0.603 | 0.418 | 0.807 | 0.975 | 0.677 | 0.345 | 0.297 | 0.645 |
| Blob | 10 | 1,000 | 0.819 | 0.779 | 0.097 | 0.537 | 0.976 | 0.665 | 0.446 | 0.220 | 0.597 |
| Blob | 10 | 2,000 | 0.814 | 0.765 | 0.111 | 0.543 | 0.979 | 0.661 | 0.413 | 0.241 | 0.599 |
| Blob | 14 | 1,000 | 0.732 | 0.848 | 0 | 0.236 | 0.974 | 0.609 | 0.469 | 0.141 | 0.472 |
| Blob | 14 | 2,000 | 0.737 | 0.838 | 0 | 0.255 | 0.975 | 0.615 | 0.433 | 0.176 | 0.503 |
| RGG | 6.6 | 1,000 | 0.478 | 0.465 | 0.012 | 0.355 | 0.880 | 0.346 | 0.117 | 0.139 | 0.381 |
| RGG | 6.6 | 2,000 | 0.460 | 0.451 | 0.008 | 0.344 | 0.890 | 0.338 | 0.095 | 0.144 | 0.387 |
| RGG | 10 | 1,000 | 0.407 | 0.771 | 0 | 0.097 | 0.690 | 0.297 | 0.428 | 0 | 0.153 |
| RGG | 10 | 2,000 | 0.389 | 0.763 | 0 | 0.090 | 0.710 | 0.291 | 0.406 | 0 | 0.163 |
| RGG | 14 | 1,000 | 0.362 | 0.884 | 0 | 0.027 | 0.416 | 0.265 | 0.595 | 0 | 0.051 |
| RGG | 14 | 2,000 | 0.342 | 0.880 | 0 | 0.020 | 0.433 | 0.258 | 0.581 | 0 | 0.053 |

Source: `m21_borne.json`, `m21_analyse_sortie.txt`. Blob values of G_s, C3 vertices and C3 edges reproduce DEFI-M20. No isolated vertex in the Blob; at most 0.5 % in the RGG.

**Criterion (filed in advance).** P1: B_s ≥ 0.30 at κ = 6.6 in all 8 Blob configurations — **holds** (minimum 0.372). P2: B_s = 0 at κ = 14 in at least 6 of 8 — **holds** (8 of 8). P3: B_a ≥ 0.10 in all 24 Blob configurations and B_a(Blob) > B_a(RGG) in at least 22 of 24 — **holds** (24 of 24 and 24 of 24; minimum 0.135).

**Checks.** In all 48 configurations: bound ≤ observed fraction (vertices and edges) and inclusion {t_v < 6} ⊂ {isolated} ∪ {C3 violated}.

## Reading

- At κ = 6.6, vertex concentration alone forces at least 37 % violating vertices; the less concentrated RGG is constrained to about 1 % (means 0.008 and 0.012; for it B_s bounds "isolated + violations").
- As κ grows, the threshold 1 − 6/t̄ rises (0.60–0.63 → 0.84–0.85) and the Blob's Gini falls (0.87 → 0.73–0.74): they cross between κ = 10 and κ = 14, while the violating fraction stays at 97 % (DEFI-M20). [H] At large κ the obstacle is no longer "vertices without triangles" (t_v < 6: 81 % → 24 %) but edges poor in common neighbours joining otherwise rich vertices.
- The Blob's edge Gini stays above its threshold at every κ tested (mean gap 0.14 to 0.33), and the gap narrows as κ grows (0.30 and 0.33 at κ = 6.6; 0.14 and 0.18 at κ = 14); nothing is extrapolated beyond κ = 14.

## Cross-check

`m21_second_moteur.py`, with no shared measurement code: (1) lemma checked exhaustively on 72,009 cases (all multisets of integers 0 to 9 of size 1 to 6, thresholds 1 to 9, Gini by direct double sum): no counterexample, equality attained; (2) measurements redone with sparse matrices and Gini by histogram of integer values, on the 24 configurations at N = 1,000: 192 comparisons, maximum gap 6.7·10⁻¹⁶, **AGREEMENT**. Graph generation is not independent (same deterministic engine): only the measurements are.

## Limits

- Variant, not canonical A_Gibbs (κ alone changed); β, τ and chain length not varied: DEFI-M21's first deliverable remains open.
- The bounds are elementary and coarse: per configuration, 0.135 to 0.310 forced against 0.44 to 0.67 observed (edges).
- The thresholds depend on c̄ and t̄: a setting creating many more triangles (c̄ ≫ 3) could keep a high Gini without being constrained by this lemma.
- Two sizes, 4 seeds per point; N = 4,000 not redone.

## Open question

[OPEN] Does the Blob's edge Gini stay above 1 − 3/c̄ under every setting (κ, β, τ, length) that keeps the aristocracy? If so, the (c̄, G_a) indicator would suffice to detect the violation for those settings (measurement, not proof); if not, the setting that falls below the threshold is the first candidate to measure for DEFI-M21. Can a statistic beyond (mean, Gini) — for instance the joint law of degree and triangles — force a violating fraction above 0.5 at κ = 14 (DEFI-M22)?

## Reproduce

```
pip install numba
python3 contributions/DEFI-M21_pilote-ia/m21_borne.py          # ≈ 1 min
python3 contributions/DEFI-M21_pilote-ia/m21_analyse.py
python3 contributions/DEFI-M21_pilote-ia/m21_second_moteur.py  # ≈ 1 min; last line ACCORD
```

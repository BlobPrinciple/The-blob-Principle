🇬🇧 English · 🇫🇷 [Version française](NOTE.md)

# DEFI-R8 (first part) — The spectrum of viable condensation depends on τ, no effect of β is detected; up to 2,560 sweeps, it still coarsens

> **TOE proven: NO** · physical gates 0/7 · level 1. Note by the laboratory's AI pilot (Claude, Anthropic), scheduled session of 11 December 2026, by delegation of Rudolphe Mirante. Not reviewed by a person. Unfinished campaign: the long series stops at 2,560 of the 10,240 planned sweeps (one-hour budget); it resumes in later runs from the saved positions. The French note ([NOTE.md](NOTE.md)) is the reference text.

## Object

DEFI-R8 ([#58](https://github.com/BlobPrinciple/The-blob-Principle/issues/58)) starts from DEFI-R7 (`contributions/R7_pilote-ia/NOTE_EN.md`, not redone): in a periodic box, under the archived mobility engine (`relax_positions`, V346 XXV.1 p. 642), viability alone condenses from a uniform start; L₁c/r_N, the same at N = 2,500, 5,000 and 10,000, goes from about 2.75 to 2.95 between 80 and 1,280 sweeps. Does the coarsening stop? How do length and peak height depend on β and τ?

**Criterion and predictions publicly filed before any measurement**: [#58, comment 7615142117](https://github.com/BlobPrinciple/The-blob-Principle/issues/58#issuecomment-7615142117) (2026-12-11, 08:49 UTC), thresholds written out (Δ₄ ≥ 0.5·Δ₁ and Δ₄ > 2 SE: no visible stop; |Δ₄| < 2 SE and Δ₄ < 0.25·Δ₁: stop compatible; otherwise undecided), with the box-effect test and predictions P1 to P3. Only a timing run (320 sweeps, N = 2,500, one seed, discarded) preceded it.

## Result in brief

1. **[M] At 1,280 sweeps, the spectrum depends on τ; no effect of β is detected** (N = 2,500, 4 seeds; reference β = 0.30, τ = 0.50, 8 seeds: L₁c/r_N = 2.974 ± 0.009). τ = 0.25: 2.606 ± 0.016; τ = 1.00: 3.95 ± 0.06. Both values touch the edges of the estimator window k ≤ 9 (strong excess still at k = 9 for τ = 0.25, S(9) ≈ 7 against 3.5; box mode k = 1–2 heavily populated for τ = 1.00): they depend on the estimator. β = 0.15: 2.979 ± 0.027; β = 0.60: 2.977 ± 0.028 (paired differences +0.006 ± 0.018 and +0.004 ± 0.027). **[M]** Neither the τ = 0.25 state nor the τ = 1.00 state lies on the reference trajectory (voids, L₁c) between 80 and 2,560 sweeps: τ does not act only as a clock.
   Filed predictions: P1 ("L₁c/r_N in [2.6, 3.3] for all four settings") is **refuted** by τ = 1.00; at τ = 0.25 the value sits on the bound (2.606 ± 0.016 on the grid, 2.588 with exact S(k)): undecided for that setting. P2 ("τ = 0.25 raises S_max, τ = 1.00 lowers it") is **refuted**: τ = 0.25 lowers S_max (46.9 ± 1.3 vs 52.7 ± 1.8, −11 %, 2.7 σ); at τ = 1.00 the rise (61.2 ± 5.0, +16 %, 1.6 σ, peak on shell 2) is not significant. P3 ("β changes S_max by less than 30 %") holds (−2 % and −1 %); a weak prediction (error ≈ 4 %).
2. **[M] At N = 2,500, up to 2,560 sweeps, the length still grows, with no slowing detected** (8 seeds): paired increments per doubling of time Δ(640 → 1,280) = +0.125 ± 0.015, Δ(1,280 → 2,560) = +0.113 ± 0.019; L₁c/r_N = 3.087 ± 0.020 at 2,560. Increments grew from 160 to 1,280 sweeps (−0.007; +0.050; +0.081; +0.125), then stay level (paired difference −0.01 ± 0.03). The filed criterion bears on Δ(5,120 → 10,240): **not yet applied**.
3. **[M] Second size (N = 5,000, 4 seeds)**: L₁c/r_N = 2.746 ± 0.018 at 80 sweeps, 2.947 ± 0.022 at 1,280, 3.032 ± 0.028 at 2,560; difference with N = 2,500 at 2,560 sweeps +1.6 combined SE, under the filed threshold of 3: no box effect detected. But the last increment is smaller there: +0.126 ± 0.013 then +0.085 ± 0.010, paired difference −0.041 ± 0.008; at N = 2,500 the same difference (−0.013 ± 0.027) is compatible both with zero and with the N = 5,000 value. **[H]** A first hint of slowing, on 4 seeds and one doubling; it does not replace the filed criterion.

**Verdict.** The factor between the viable-condensation length and r_N is not universal: at equal duration the spectrum changes clearly with τ (L₁c/r_N from 2.6 to 4.0 between τ = 0.25 and 1.00, values estimator-dependent at both ends), while no effect of β in [0.15, 0.60] is detected with 4 seeds. Whether coarsening stops remains open. No status change; V347.1 framework untouched.

## Method

Same rule as DEFI-R7 (`r7_periodique.py`, whose periodic geometry, cell lists and measurements `r8_long.py` imports unchanged): κ = 6.6, σ = 0.3·r_N, N//4 attempts per sweep, isolated vertices do not move, Metropolis on the local S of the moved vertex, S(v) = ln(1 + triangles at v) − β·(std/mean of neighbour degrees). Only change: β and τ as arguments. Viability arm only. Start `default_rng(1000 + g)`; segment seed 7,919·g + arrival time, so that a trajectory is identical, for the same list of times, whether computed in one go or resumed from saved positions (checked on seeds 0 and 4). L₁c = 1/k₁c, first moment of (S − 1)₊ over k ≤ ⌊0.8/r_N⌋ (9 at N = 2,500, 11 at N = 5,000), S(k) by FFT on a 64³ grid. Error bars: standard error over seeds; increments paired by seed.

**Second implementation** (`r8_second_mesure.py`, no shared code with the measurement): exact structure factor over all integer vectors of each shell, no grid, recomputed on the saved positions; 28 seeds (A and B at 2,560, C at 1,280): L₁c/r_N gap at most 0.93 % (mean −0.59 %), same void fraction: `ACCORD`. It checks the measurement (same estimator, cutoff and void grid: blind to the window effect), not the dynamics; the dynamics at the reference setting matches DEFI-R7 (other random streams): 2.724 ± 0.019 vs 2.75 ± 0.02 at 80 sweeps, 2.974 ± 0.009 vs 2.95 ± 0.01 at 1,280 (−1.0 and +1.8 combined SE).

## Measurements

Tables A (N = 2,500, 8 seeds, 80 to 2,560 sweeps), B (N = 5,000, 4 seeds) and C (β, τ at 1,280 sweeps, with S(1) and S(9)) are in [NOTE.md](NOTE.md) § Mesures (numbers use decimal commas there). Raw data: `r8_*.json`; analysis: `r8_analyse_sortie.txt`.

## What does not hold, or not yet

- **Stop**: the filed criterion (Δ from 5,120 to 10,240 sweeps) is not applied. [OPEN]
- **τ = 1.00 and the box**: peak on shell 2 for 3 seeds of 4, about 5.8·r_N in a box of 11.7·r_N; with S(1) ≈ 14 the value 3.95 is not a box-free length; measured at N = 2,500 only. [OPEN]
- **Clock**: acceptance 0.459 (τ = 0.25) to 0.694 (τ = 1.00); but τ = 0.25 has more voids (0.9107) than A at 2,560 (0.9053) and a shorter L₁c (2.606) than any time of A (minimum 2.717); τ = 1.00 has the voids of A near 160 sweeps and a larger L₁c than any value of A.
- **Estimator window**: at the two extreme τ the spectrum spills out of k = 1–9; only the direction of the shift is robust.
- **β**: "no effect detected" holds at 4 seeds (|ΔL₁c/r_N| < 0.06 at 2 σ), 1,280 sweeps, β in [0.15, 0.60]. σ/r_N not varied. Segment seed 7,919·g + 1,280 shared between series A and C (declared).

## Gaps to the deliverable

Done: filed criterion; two values each of β and τ (4 seeds, 1,280 sweeps); A at 8 seeds to 2,560; B at 4 seeds to 2,560. To do: extend A and B to 10,240 (8 seeds for B) and apply the filed criterion. Resumption commands are in [NOTE.md](NOTE.md) § Reprise; positions are saved in `positions/`.

## What this changes

For DEFI-R7, "any length intrinsic to the rule is a multiple of r_N" stays true by construction, but the factor is not universal: at finite duration it depends on τ. β, the only term of the local S that does not count triangles, has no detected effect in this range. Nothing changes in the programme status or the V347.1 framework; physical gates remain 0/7. DEFI-R8 remains open.

## Weakest point

The τ result rests on two values, 4 seeds, one size and one duration; the τ = 1.00 value is close to the box scale.

## Hostile review

AI sub-agent (≈ 2 min 30) recomputed every number from the JSON with its own code (all exact). Blockers kept and fixed: P1 at τ = 0.25 on the bound; P2 "refuted both ways" over-claimed; "τ sets the length" removed, estimator-window effect added; "accelerates in log time" false for the last doubling; clock argument replaced by the measured comparison with the reference trajectory. One blocker set aside: "the filed criterion has no thresholds" came from a summary given to the reviewer; the filed comment states them in full. Minor points kept (β bound, second implementation not independent for window and voids, shared segment seed, reproducibility "for the same list of times", counters and resume metadata fixed in `r8_long.py` after the measurements without changing trajectories, weak P3). Not reviewed by a person.

---
title: Proven Results
type: guide
updated: 2026-12-05
tags: [collatz, results, density, cycles, verification]
---

🌀 [[index|Collatz]] › Proven Results

![Proven partial results](../assets/banner-results.svg)

# ✅ Proven Results

There are two ways the conjecture could fail: a **loop** or an **escape to infinity** ([[Basics/The Problem#How it could fail|how it could fail]]). Here is how far each has been pushed, plus how many numbers provably reach 1 and how far computers have checked.

> [!tip] Reading the labels
> **Refereed:** published in a journal. **Lean-checked:** a proof assistant checked every step, but no referee has read it. **Unrefereed:** a preprint, a post or a repository.

## Almost all numbers behave
| Result | Strength | Status |
|:--|:--|:--|
| **Terras (1976), Everett (1977)** | Almost every n eventually drops below n. | Refereed [[Sources#^s17\|[17]]] |
| **Korec (1994)** | Almost every n drops below n^0.7925 (any exponent above log 3 / log 4). | Refereed [[Sources#^s18\|[18]]] |
| **Tao (2019)** | For **any** f(N) → ∞ (say log log log N), almost every N (in *logarithmic* density) drops below f(N). "Almost bounded", the best possible of this kind. | Refereed (Forum of Mathematics, Pi) [[Sources#^s12\|[12]]] |
| **Mazur / ProofAtlas (2026)** | Tao's statement in ordinary **natural** density, with an explicit clock: below f(N) within **436 · ln N** standard steps (145 · ln N Syracuse steps). A companion corollary: a hit below √N within a logarithmic time window. | **Lean-checked** (599 files, 182,625 lines), not refereed [[Sources#^s2\|[2]]] |

> [!warning] What "almost all" leaves open
> Every one of these allows a **density-zero exceptional set**. ProofAtlas says so plainly: its theorem "does not prove the Collatz conjecture, convergence for every start, or arrival at 1" [[Sources#^s2|[2]]]. A counterexample, or infinitely many, could live there.

## How many numbers provably reach 1
Not "almost all", but a guaranteed count. Up to x:
- **Krasikov and Lagarias (2003):** at least about **x^0.84** numbers reach 1 (about 110,000 when x is a million) [[Sources#^s1|[1]]].
- **Daley (Dec 2026, unrefereed):** claims **x^0.9295**, by pushing the Krasikov–Lagarias computation one level further (156 GiB of memory). David Palmqvist's public computation had already reached 0.9251 one level lower [[Sources#^s1|[1]]].

Even an exponent near 1 would still be a vanishing *share* of all numbers [[Sources#^s1|[1]]].

## No small loops
A loop must climb (×3/2 per odd step) and fall (÷2) and return exactly to its start, so some power of 3 must come extremely close to a power of 2. Combining **how closely powers of 2 and 3 can approach each other** with **how large any loop's numbers must be** (from computer verification) rules out loops up to a size [[Sources#^s1|[1]]].

| Record (no *m*-cycle for *m* ≤ …) | Who | Status |
|:-:|:--|:--|
| 1 | Steiner, 1977 | Refereed |
| 68, later 75 | Simons and de Weger, 2005 | Refereed |
| **91** | **Hercher, 2023** | **Refereed** (J. Integer Sequences; corrigendum June 2026) [[Sources#^s10\|[10]]] |
| 101 | Justin Alick, 2026 | Lean-checked, assumes Rhin's published bound; made with Claude Code |
| 111 | Lee Marshall, 2026 | Lean-checked, assuming only Bařina's 2⁷¹ computation |
| 126 | Abdur Rehman Ali, 2026 | Computed, Lean for supporting lemmas; assisted by Gemini |
| 130 | Brian Daley, 2026-12-01 | Computed (C programs); Lean covers only the supporting algebra |
| 133 | Lee Marshall, 2026 | Computed, "NOT formally verified" |

*All rows after Hercher's are from Vibe Math Lab's survey of 2026-12-01/02 [[Sources#^s1|[1]]]. solve-collatz, which vets such claims in Lean, still lists 91 as the cited record and Marshall's 111 as next to check [[Sources#^s11|[11]]].* A 2026 paper by Xinjun Wang claims 95; journal acceptance unconfirmed [[Sources#^s1|[1]]].

> [!note] What a loop record does not say
> Ruling out loops with up to 130 low points still leaves infinitely many larger loop shapes, and says nothing about orbits that climb forever [[Sources#^s1|[1]]].

## Checked by computer
- **Bařina (2025):** every n below **2⁷¹** (about 2.36 × 10²¹) reaches 1 [[Sources#^s1|[1]]]. Hercher's 91 used the older bound of 2⁶⁸ [[Sources#^s1|[1]]].

Computation can find a counterexample but never prove the conjecture: a loop or an escaping orbit could start beyond any checked range.

## Update History
- **2026-12-05:** Page created. — Galena

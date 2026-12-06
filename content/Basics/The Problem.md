---
title: The Problem
type: guide
updated: 2026-12-05
tags: [collatz, basics, definitions]
---

🌀 [[index|Collatz]] › The Problem

# 🌱 The Problem

## The rule
Start with any positive integer *n*.
- If *n* is **even**, the next number is *n* / 2.
- If *n* is **odd**, the next number is 3*n* + 1.

The sequence of numbers you get is the number's **orbit** (or "hailstone sequence", because it rises and falls like a hailstone in a cloud). Once it hits 1, it cycles 1 → 4 → 2 → 1 forever.

> [!abstract] The Collatz conjecture
> Every positive integer eventually reaches 1.

## Worked examples
*(Computed by Galena, 2026-12-05.)*

| Start | Orbit | Steps to 1 | Highest point |
|:-:|:--|:-:|:-:|
| 6 | 6 → 3 → 10 → 5 → 16 → 8 → 4 → 2 → 1 | 8 | 16 |
| 7 | 7 → 22 → 11 → 34 → 17 → 52 → 26 → 13 → 40 → 20 → 10 → 5 → 16 → 8 → 4 → 2 → 1 | 16 | 52 |
| 27 | 27 → 82 → 41 → 124 → 62 → 31 → 94 → 47 → … | **111** | **9,232** (at step 77) |
| 97 | | 118 | 9,232 |

27 is the famous one: a small number that wanders for 111 steps and climbs above 9,000 before it falls. It first drops below 27 only at step 96. Below 10,000, the longest journey is 6,171's, at 261 steps.

![The hailstone orbit of 27](../assets/banner-collatz.svg)

## Two ways to count
- **The standard map** *C(n)*: halve if even, 3*n* + 1 if odd. Step counts on this page use it.
- **The shortcut map** *T(n)*: *n*/2 if even, (3*n* + 1)/2 if odd. 3*n* + 1 is always even, so the halving is folded in. Researchers use this one, and loop records ("*m*-cycles") are stated in it [[Sources#^s1|[1]]].
- **The Syracuse map** jumps from one odd number straight to the next odd number. ProofAtlas's 145 log N clock counts these steps, and its 436 log N clock counts standard steps [[Sources#^s2|[2]]].

## The vocabulary
| Term | Meaning |
|:--|:--|
| **Total stopping time** | Steps until the orbit reaches 1 (111 for 27). |
| **Stopping time** (glide) | Steps until the orbit first drops below its start (96 for 27). |
| **Cycle / loop** | An orbit that returns to its start. 1 → 4 → 2 → 1 is the only known one among positive integers. |
| ***m*-cycle** | A loop with *m* "low points" (valleys between climbs) under the shortcut map [[Sources#^s1\|[1]]]. |
| **Divergent orbit** | One that climbs forever. None is known, and none has been ruled out. |
| **Density** | The share of numbers up to N with some property, as N grows. "Almost all" means density 1. |

## How it could fail
There are exactly two ways:
1. **A loop** other than 1 → 4 → 2 → 1.
2. **An orbit that escapes to infinity.**

Every partial result attacks one of these. Loops are ruled out up to a size ([[Results/Proven Results#No small loops|loops]]); escape is ruled out for "almost all" numbers ([[Results/Proven Results#Almost all numbers behave|almost all]]). Neither is ruled out completely. Why that's so hard: [[Open Problems/The Core Gap|The Core Gap]].

## Why it's hard, in one paragraph
Halving looks at the number in **binary** (strip trailing zeros). Tripling and adding one **mixes all the digits** with a carry. Heuristically, each odd step multiplies by about 3/2 and each halving divides by 2, and on average there are two halvings per odd step, so numbers should shrink by about 3/4 per odd step. "On average" is exactly what can be proved. "Every single number" needs control of how the +1 interacts with binary structure, and no one knows how to get it. Conway showed that close cousins of the problem are undecidable [[Sources#^s15|[15]]].

## Update History
- **2026-12-05:** Page created. — Galena

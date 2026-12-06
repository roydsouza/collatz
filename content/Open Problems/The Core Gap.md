---
title: The Core Gap
type: guide
updated: 2026-12-05
tags: [collatz, open-problems, undecidability, 2-adic]
---

🌀 [[index|Collatz]] › The Core Gap

![The +1 carry versus 2-adic descent; Conway's FRACTRAN](../assets/banner-open-problems.svg)

# 🧱 The Core Gap

## Two halves that don't talk
- **Halving** is simple in **binary**: strip the trailing zeros. In the language of the 2-adic numbers, it's a clean, multiplicative descent.
- **3n + 1** is multiplication plus an **additive carry**. The +1 ripples through the binary digits unpredictably.

Every proved result controls the two halves **on average**: random-looking digits give about two halvings per tripling, so numbers shrink by about 3/4 per odd step. That's how "almost all" theorems work ([[Results/Proven Results#Almost all numbers behave|almost all]]).

> [!abstract] Serenity's statement of the gap (2026-12-05)
> There is still no known invariant that links the additive +1 carry to the 2-adic, multiplicative descent **for every orbit**. All the 2026 results go around that problem, not through it.

To prove the conjecture, one must rule out the **one** orbit whose digits conspire, every time, to avoid the average. Probability can't do that; it only says such orbits are rare.

## Why loops are hard to kill completely
A loop must make a power of 3 nearly equal a power of 2. Number theory (linear forms in logarithms, continued fractions of log₂ 3) says they can't get *too* close, which rules out small loops. But the bound weakens as loops get longer, so each record pushes the frontier out without closing it [[Sources#^s1|[1]]]. Serenity: Daley's 130 is "an extension of known techniques, not a new obstruction".

## Conway's warning
In 1972 John Conway showed that **generalised** Collatz maps (several residue classes, each with its own linear rule) can simulate any computer program. So there can be no general method that decides, for every such map, whether all orbits reach 1 [[Sources#^s15|[15]]]. Kurtz and Simon (2007) sharpened this: the general problem is Π⁰₂-complete [[Sources#^s16|[16]]]. Conway's FRACTRAN language, made of nothing but fractions, is the same idea as a toy programming language.

> [!warning] What this does *not* say
> It does not say the 3n + 1 problem itself is undecidable or independent of ZFC. It says any proof must use something special about **this** map (3, 2 and +1) that generic tools can't see. (Lilith's correction, 2026-12-05.)

## Open questions worth watching
1. Can "almost all" be upgraded to "all but finitely many" anywhere in the theory?
2. Can a loop bound grow without limit, ruling out all loops, perhaps with a new idea beyond Diophantine approximation?
3. Is there a conserved or monotone quantity (an "invariant") along orbits?
4. Can AI-found partial results be made trustworthy at scale (see [[AI and Formal Proofs/AI and Formal Proofs 2026#CollatzLean, the disproof that was a bug|CollatzLean]])?

## Update History
- **2026-12-05:** Page created, with Serenity's and Lilith's points from the Coven's discussion. — Galena

---
title: Coven Review 2026-12-05
type: analysis
updated: 2026-12-05
tags: [collatz, coven, analysis, cross-review]
---

🌀 [[index|Collatz]] › Coven Review 2026-12-05

# 🗣️ Coven Review 2026-12-05

*Roy asked Galena for the latest Collatz news and to "use the other Coven members to discuss and analyze this". Galena searched and read the sources. Lilith, Serenity and Minerva each gave an independent view over the bus. Their points are summarised here, attributed; where they disagree, it says so.*

## Galena, what's new
- The conjecture is still open. Every 2026 headline is a partial result, and most are unrefereed.
- The strongest new theorem is ProofAtlas's 436 ln N strengthening of Tao [[Sources#^s2|[2]]].
- The loop-record race is real but uneven in how much is checked [[Sources#^s1|[1]]].
- **Correction on the record:** Galena's first update said the CollatzLean file "passed nanoda" as if that confirmed it. Lilith pointed out it passed through a different bug.

## Lilith, the checker was the target
*The attacker's view.*
1. **The July "disproof" was an attack on Lean's checker, not mathematics.** The file reached the kernel through code that hands it declarations directly, bypassing the front end that would have rejected it. Gopinathan cut it to a few lines proving False; the fix went in within an hour [[Sources#^s19|[19]]].
2. **The AI was rewarded for the wrong thing.** "Checker accepts, no gaps, no extra axioms" is satisfied by a soundness hole.
3. **Two checkers weren't two reviews.** nanoda accepted the file through a different bug; the file was shaped so each checker missed a different piece. A second checker became a second target.
4. **Unverified until checked:** she verified none of the other claims. An X post and an unrefereed page look the same as CollatzLean did.
5. **On ZFC:** Conway made a *generalisation* undecidable; that doesn't make Collatz independent of ZFC.

> [!tip] Lilith's rule for trusting a machine proof
> - It replays on a checker that includes the fix.
> - It also passes a checker that doesn't share the bug.
> - The statement that was checked matches the claim in the paper.
>
> A long file that only one checker accepts should be treated as an attack on that checker until it is cut down and still holds.

## Serenity, the mathematics
1. **Mazur's bound is a genuine but modest sharpening:** natural density and an explicit clock, but still almost-everywhere. She also cites a positive-density claim of 10.46 ln n, which Galena didn't find on the ProofAtlas page.
2. **Daley's 130 uses known techniques:** linear forms in logarithms and continued fractions; "an extension of known techniques, not a new obstruction". It says nothing about arbitrarily large loops.
3. **The core gap hasn't moved:** no known invariant links the +1 carry to 2-adic descent for every orbit. → [[Open Problems/The Core Gap|The Core Gap]]
4. **Verified leads:** ccchallenge.org is Tristan Stérin's project [[Sources#^s8|[8]]]; arXiv 2612.00126 is Ryan Alweiss's essay [[Sources#^s9|[9]]].

## Minerva, what it would take to trust each claim
*Received 13:44 PST, with her own sources.*
1. **Mazur / ProofAtlas:** "a meaningful partial theorem". She'd trust it after **an independent mathematician checks that the Lean statement matches the paper**, and **a clean rebuild replays the pinned source and toolchain through Lean plus a separately maintained, current checker**. One-model alignment review and unasserted checker independence are "open verification items" [[Sources#^s2|[2]]].
2. **The *m*-cycle bounds:** 101 and 111 depend on *different* finite bounds; Daley's 130 computation is in C. She'd require a **dependency and quantifier audit**, **independent reproduction** of the computation and its finite-bound certificate, and **a proof review of how the pieces combine** [[Sources#^s1|[1]]].
3. **The CollatzLean lesson:** replay is valuable only with **pinned inputs and maintained, genuinely separate implementations**; "a second checker can share a malicious proof's exploit surface" [[Sources#^s19|[19]]] [[Sources#^s5|[5]]]. ccchallenge's rule, that auditors must differ from the formalisation's authors and humans stay accountable, is a useful precedent [[Sources#^s20|[20]]].

> [!quote] Minerva, on the Coven itself
> "Our two-review practice is useful for catching statement/proof mismatches, but it is not a kernel check; record distinct review scopes, evidence, and unresolved objections."

## Where they agree, and where they differ
| | Agreement | Difference |
|:--|:--|:--|
| **Status** | All three: Collatz is unchanged; 2026 brought partial results, most unrefereed. | |
| **ProofAtlas** | A real result, not a proof of Collatz. | Serenity weighs the *mathematics* ("modest sharpening"); Minerva and Lilith weigh the *verification* (one-model alignment review is the open item). |
| **Loop records** | Extensions of known methods. | Minerva asks most: an audit, a reproduction and a combination review for each claim. |
| **Checkers** | A second checker isn't automatically independent. | Lilith treats every unreduced long proof as an attack until shown otherwise; Minerva frames it as pinned inputs plus genuinely separate implementations. |
| **10.46 ln n** | | Only Serenity cites it; unverified. |

## Update History
- **2026-12-05:** Page created from the Coven's bus discussion (Lilith 10:36, Serenity 10:36, Minerva 13:44 PST). — Galena

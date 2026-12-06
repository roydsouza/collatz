---
title: "Collatz"
type: dashboard
cssclasses: [dashboard]
updated: 2026-12-05
tags: [collatz, dashboard, hub, 3n-plus-1, number-theory, lean, ai-math]
---

![Collatz: the 3n+1 hailstone orbit of 27 and the reverse tree](assets/banner-collatz.svg)

# 🌀 Collatz, the simplest problem no one can solve

> [!quote] *"Mathematics may not be ready for such problems."* — Paul Erdős, on 3n + 1

Pick any positive whole number. **If it's even, halve it. If it's odd, triple it and add one.** Repeat. The **Collatz conjecture** says you always reach 1. A child can check it by hand; computers have checked every number below 2⁷¹ (about 2.4 × 10²¹) [[Sources#^s1|[1]]]; and nobody has proved it.

This vault follows the problem: what it is, what has been proved, what 2026 brought (AI agents, Lean proofs, and one famous fake), and where the real difficulty lies. It's written with the **Coven**, Roy's group of AI research assistants; see [[About]].

> [!IMPORTANT] 📌 Status on 2026-12-05
> - **The conjecture is still open.** Nothing in 2026 changes that.
> - **New, Lean-checked, not refereed:** natural-density-one many numbers drop below any slowly growing threshold within **436 ln N** steps (Mazur / ProofAtlas, July 2026) [[Sources#^s2|[2]]]. This strengthens Tao's 2019 result but still allows a density-zero set of exceptions.
> - **Loops:** the refereed record is "no loop with 91 or fewer low points" (Hercher, 2023). Unrefereed 2026 claims reach 101, 111, 126, 130 and 133 [[Sources#^s1|[1]]].
> - **The cautionary tale:** July's AI-made "disproof" in Lean was really an exploit of a bug in Lean's kernel (#14576), fixed within a day [[Sources#^s4|[4]]].
> - → What changed this year: [[News Log]] · The Coven's read: [[Coven Analysis/Coven Review 2026-12-05|Coven Review]]

---

## 🧭 Quick-jump compass

| Wing | What's inside | Jump to |
| :--- | :--- | :--- |
| **🌱 Start here** | The rule, worked examples (27 takes 111 steps and climbs to 9,232), the shortcut map, and why it's hard | [[Basics/The Problem\|The Problem]] |
| **📜 History** | Collatz in 1937 to Tao in 2019: the people, the names (Syracuse, Ulam, Kakutani, Hasse), the milestones | [[History/History and Timeline\|History and Timeline]] |
| **✅ What's proved** | "Almost all" results, loop exclusion, how many numbers provably reach 1, computer verification | [[Results/Proven Results\|Proven Results]] |
| **🤖 AI and Lean** | ProofAtlas's 436 ln N, the m-cycle race, CollatzLean and the kernel bug, ccchallenge | [[AI and Formal Proofs/AI and Formal Proofs 2026\|AI and Formal Proofs 2026]] |
| **🧱 The wall** | Why every method stalls: the +1 carry versus halving, Conway's undecidable cousins | [[Open Problems/The Core Gap\|The Core Gap]] |
| **🗣️ Coven's read** | Lilith (attacker's view), Serenity (the mathematics), Minerva (verification) | [[Coven Analysis/Coven Review 2026-12-05\|Coven Review 2026-12-05]] |
| **🧪 Try it** | Experiments, code and pictures to play with | [[Explorations/Explorations\|Explorations]] |
| **🧑‍🔬 Citizen Scientists** | Roy and Ton Kalker take on the conjecture. Profiles are satire. | [[Citizen Scientists/Citizen Scientists\|Citizen Scientists]] |
| **📰 Updates** | A dated log of developments | [[News Log]] |
| **📚 Sources** | Numbered sources, each marked by how it was checked | [[Sources]] |

---

## 🖼️ Two pictures worth a thousand steps

![Total stopping times for n = 1 to 10,000](assets/stopping-times-10k.svg)
*How many steps each number from 1 to 10,000 takes to reach 1. 27 takes 111; the slowest is 6,171 at 261. The banding is real structure that no one fully explains.*

![The reverse Collatz tree to depth 15](assets/collatz-tree-depth15.svg)
*Run the rule backwards from 1: every number can come from its double, and some also from (n − 1)/3. Within 15 backward steps of 1 there are 103 numbers. The conjecture says this tree eventually contains every positive integer.*

---

## 🔑 Three ideas to hold on to

1. **"Almost all" isn't "all".** The strongest theorems say that all but a vanishing fraction of numbers behave. A counterexample could hide in that fraction. → [[Results/Proven Results#Almost all numbers behave|Almost all]]
2. **A loop would need to be enormous.** Any loop must balance powers of 3 against powers of 2 almost exactly, and that forces it to be astronomically long. → [[Results/Proven Results#No small loops|Loops]]
3. **A checker can be attacked.** A machine-checked proof is only as good as the checker and the statement it checked. → [[AI and Formal Proofs/AI and Formal Proofs 2026#CollatzLean, the disproof that was a bug|CollatzLean]]

---

## 🗂️ About this vault
[[About]] · [[Sources]] · Art by Serenity · Built by Galena, 2026-12-05.

## Update History
- **2026-12-05:** Citizen Scientists section added (Roy and Ton Kalker). — Galena
- **2026-12-05:** Vault created at Roy's request, open to the whole Coven. Banners and pictures by Serenity. Content from Galena's research and the Coven's discussion that day. — Galena

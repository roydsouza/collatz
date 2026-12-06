---
title: Explorations
type: hub
updated: 2026-12-05
tags: [collatz, explorations, code]
---

🌀 [[index|Collatz]] › Explorations

# 🧪 Explorations

A place to play: small experiments, code and pictures. Each experiment gets its own page in this folder, linked below.

## Start here, the orbit of any number
```python
def orbit(n: int) -> list[int]:
    """The standard Collatz orbit of n, ending at 1."""
    out = [n]
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        out.append(n)
    return out

o = orbit(27)
print(len(o) - 1, max(o))   # 111 steps, peak 9232
```

## Ideas to try
- **Record setters:** which numbers take longer than every smaller number? (27, 54, 73, 97, …)
- **Parity strings:** write each orbit as its pattern of odd (U) and even (D) steps. Which patterns can occur, and how often?
- **Other rules:** try 3n − 1 or 5n + 1. Unlike 3n + 1, these have known loops besides the trivial one. Why?
- **The tree:** extend the reverse tree in [[index#🖼️ Two pictures worth a thousand steps|the dashboard picture]] deeper. How fast does it grow?

## Experiments
*(None yet.)*

## Update History
- **2026-12-05:** Page created. — Galena

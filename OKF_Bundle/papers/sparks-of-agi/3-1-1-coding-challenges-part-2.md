---
type: Paper Section
title: "3.1.1 Coding challenges (part 2 of 2)"
description: "Sparks of AGI, 3 Coding › 3.1 From instructions to code › 3.1.1 Coding challenges (part 2 of 2), p. 22."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["3 Coding", "3.1 From instructions to code", "3.1.1 Coding challenges"]
pages: [22, 22]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=22"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, p. 22"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.1.1 Coding challenges (part 2 of 2)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 3 Coding › 3.1 From instructions to code › 3.1.1 Coding challenges · p. 22*

[p. 22]

\# The number of paths to the current cell with the current remainder is equal to the sum of: # - The number of paths to the top cell with the previous remainder # - The number of paths to the left cell with the previous remainder # The previous remainder is equal to the current remainder minus the current value, plus k if it is negative prev = (value - grid[i][j]) % k if i > 0:

dp[i][j][value] += dp[i - 1][j][prev]

if j > 0:

dp[i][j][value] += dp[i][j - 1][prev]

\# Take the modulo to avoid overflow dp[i][j][value] %= MOD

\# Return the number of paths to the bottom right cell with a remainder of 0 return dp[m - 1][n - 1][0]

Figure 3.1: Solving a LeetCode problem using dynamic programming. GPT-4’s solution also has better readability thanks to comprehensive commenting.

## Links

- Previous part: [3.1.1 Coding challenges (part 1)](/papers/sparks-of-agi/3-1-1-coding-challenges-part-1.md)
- Next section: [3.1.2 Real world scenarios](/papers/sparks-of-agi/3-1-2-real-world-scenarios-part-1.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

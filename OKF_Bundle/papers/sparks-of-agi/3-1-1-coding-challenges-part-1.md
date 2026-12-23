---
type: Paper Section
title: "3.1.1 Coding challenges (part 1 of 2)"
description: "Sparks of AGI, 3 Coding › 3.1 From instructions to code › 3.1.1 Coding challenges (part 1 of 2), pp. 21–22."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["3 Coding", "3.1 From instructions to code", "3.1.1 Coding challenges"]
pages: [21, 22]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=21"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 21–22"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.1.1 Coding challenges (part 1 of 2)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 3 Coding › 3.1 From instructions to code › 3.1.1 Coding challenges · pp. 21–22*

[p. 21]

A common way to measure coding skill is to pose coding challenges that require implementing a specific functionality or algorithm. We first benchmark GPT-4 on HumanEval [CTJ+21], a docstring-to-code dataset consisting of 164 coding problems that test various aspects of programming logic and proficiency. As shown in Table 1, GPT-4 outperforms other LLMs, including text-davinci-003 (the base model of ChatGPT) and other models trained specifically on code, code-davinci-002, and CODEGEN-16B [NPH+22].

Model GPT-4 text-davinci-003 Codex(code-davinci-002) CODEGEN-16B

Accuracy

Table 1: Zero-shot pass@1 accuracy comparison of different models on HumanEval Although GPT-4’s accuracy shows a big jump compared to previous models, it could be that GPT-4 has seen and memorized some (or all) of HumanEval during pre-training. To account for this possibility, we also evaluate it on LeetCode (https://leetcode.com), a popular platform for software engineering interviews, where new problems are constantly posted and updated. We used LeetCode in Figure 1.5 in the introduction, where GPT-4 passes all stages of mock interviews for major tech companies. Here, to test on fresh questions, we construct a benchmark of 100 LeetCode problems posted after October 8th, 2022, which is after GPT-4’s pretraining period. As seen in the example in Figure 3.1, we paste the problem instructions into a prompt, ask GPT-4 to write a python function, and use the official LeetCode online judge to check for correctness. We present the results in Table 2, where we compare GPT-4 to other models and to human performance based on LeetCode contest results (users who fail all questions are not included, and thus this is a strong sample of humans). We report both pass@1 and pass@5 accuracies, which measure whether the model produces a correct solution in the first or in the first five attempts, respectively. GPT-4 significantly outperforms the other models, and is comparable to human performance (which we measure in Appendix C.1).

```
                                   Easy          Median           Hard           Overall
pass@k                        k = 1 k = 5 k = 1 k = 5 k = 1 k = 5 k = 1 k = 5
GPT-4                          68.2    86.4   40.0    60.0    10.7    14.3    38.0    53.0
text-davinci-003               50.0    81.8    16.0    34.0    0.0     3.6    19.0    36.0
Codex (code-davinci-002)       27.3    50.0    12.0    22.0    3.6     3.6    13.0    23.0
Human (LeetCode users)             72.2            37.7            7.0            38.2
```

Table 2: Zero-shot pass@1 and pass@5 accuracies (%) on LeetCode.

[p. 22]

GPT-4

Prompt:

You are given a \*\*0-indexed\*\* \`m x n\` integer matrix \`grid\` and an integer \`k\`. You are currently at position \`(0, 0)\` and you want to reach position \`(m - 1, n - 1)\` moving only \*\*down\*\* or \*\*right\*\*. Return \*the number of paths where the sum of the elements on the path is divisible by\* \`k\`. Since the answer may be very large, return it \*\*modulo\*\* \`10\*\*9 + 7\`. \*\*Example 1:\*\*

Input: grid = [[5,2,4],[3,0,5],[0,7,2]], k = 3 Output: 2 Explanation: There are two paths where the sum of the elements on the path is divisible by k. The first path highlighted in red has a sum of 5 + 2 + 4 + 5 + 2 = 18 which is divisible by 3. The second path highlighted in blue has a sum of 5 + 3 + 0 + 5 + 2 = 15 which is divisible by 3.

\*\*Example 2:\*\*

Input: grid = [[0,0]], k = 5 Output: 1 Explanation: The path highlighted in red has a sum of 0 + 0 = 0 which is divisible by 5.

\*\*Constraints:\*\* - \`m == grid.length\` - \`n == grid[i].length\` - \`1 <= m, n <= 5 \* 10\*\*4\` - \`1 <= m \* n <= 5 \* 10\*\*4\` - \`0 <= grid[i][j] <= 100\` - \`1 <= k <= 50\` \*\*Hints:\*\* - The actual numbers in grid do not matter. What matters are the remainders you get when you divide the numbers by k. - We can use dynamic programming to solve this problem. What can we use as states? - Let dp[i][j][value] represent the number of paths where the sum of the elements on the path has a remainder of value when divided by k.

GPT-4:

class Solution(object):

def numberOfPaths(self, grid, k):

""":type grid: List[List[int]]:type k: int:rtype: int """ # Define MOD as 10\*\*9 + 7 MOD = 10\*\*9 + 7 # Get the dimensions of the grid m = len(grid) n = len(grid[0]) # Initialize a 3D dp array with all zeros # dp[i][j][value] represents the number of paths where the sum of the elements on the path has a remainder of value when divided

\# Base case: the first cell has only one path and its value is grid[0][0] % k dp[0][0][grid[0][0] % k] = 1 # Loop through the grid for i in range(m):

for j in range(n):

\# Skip the first cell if i == 0 and j == 0:

continue

\# Loop through all possible remainders for value in range(k):

## Links

- Topic: [Code generation](/topics/code-generation.md)
- Topic: [Codex](/topics/codex.md)
- Topic: [HumanEval](/topics/humaneval.md)
- Continues in: [3.1.1 Coding challenges (part 2)](/papers/sparks-of-agi/3-1-1-coding-challenges-part-2.md)
- Parent section: [3 Coding](/papers/sparks-of-agi/3-coding.md)
- Previous section: [3 Coding](/papers/sparks-of-agi/3-coding.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

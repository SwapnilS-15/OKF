---
type: Paper Section
title: "C.1 Measuring human performance on LeetCode (part 1 of 4)"
description: "Sparks of AGI, C Appendix for the Coding section › C.1 Measuring human performance on LeetCode (part 1 of 4), pp. 111–112."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["C Appendix for the Coding section", "C.1 Measuring human performance on LeetCode"]
pages: [111, 112]
part: [1, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=111"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 111–112"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# C.1 Measuring human performance on LeetCode (part 1 of 4)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › C Appendix for the Coding section › C.1 Measuring human performance on LeetCode · pp. 111–112*

[p. 111]

For each question, LeetCode posts its Acceptance rate in terms of the number of accepted submissions over

the total number of all submissions. However, we contend that this statistic may be an improper benchmark

due to the following reason: Each question’s Acceptance rate accounts for all historical submissions, and we

observe the Acceptance rates of Hard questions is usually higher than that of Medium questions. We speculate

that many of the accepted submission could be “copied-and-pasted” after the solutions are released.

|  | Contest |  |  | Problem 1 |  |  | Problem 2 |  |  | Problem 3 |  |  | Problem 4 |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Date | Name | Usersˆ* | Level | Accepted | % | Level | Accepted | % | Level | Accepted | % | Level | Accepted | % |
| 8-Oct | 314 | 14499 | Easy | 10630 | 73 | Medium | 9111 | 63 | Medium | 2124 | 15 | Hard | 2132 | 15 |
| 15-Oct | Bi 89 | 11050 | Easy | 8022 | 73 | Medium | 4770 | 43 | Medium | 1459 | 13 | Hard | 192 | 2 |
| 15-Oct | 315 | 17284 | Easy | 11930 | 69 | Medium | 11079 | 64 | Medium | 9496 | 55 | Hard | 1370 | 8 |
| 22-Oct | 316 | 14823 | Easy | 9503 | 64 | Medium | 6110 | 41 | Hard | 1550 | 10 | Hard | 1437 | 10 |
| 29-Oct | Bi 90 | 10763 | Easy | 7822 | 73 | Medium | 6902 | 64 | Medium | 3138 | 29 | Hard | 743 | 7 |
| 29-Oct | 317 | 15767 | Easy | 10900 | 69 | Medium | 5959 | 38 | Medium | 4315 | 27 | Hard | 594 | 4 |
| 5-Nov | 318 | 15723 | Easy | 11024 | 70 | Medium | 6454 | 41 | Medium | 3668 | 23 | Hard | 345 | 2 |
| 12-Nov | Bi 91 | 12527 | Easy | 9820 | 78 | Medium | 3696 | 30 | Medium | 1141 | 9 | Hard | 291 | 2 |
| 12-Nov | 319 | 15723 | Easy | 11024 | 70 | Medium | 6454 | 41 | Medium | 3668 | 23 | Hard | 345 | 2 |
| 19-Nov | 320 | 13866 | Easy | 9355 | 67 | Medium | 4931 | 36 | Medium | 1571 | 11 | Hard | 488 | 4 |
| 26-Nov | Bi 92 | 10769 | Easy | 8276 | 77 | Medium | 6206 | 58 | Medium | 4820 | 45 | Hard | 492 | 5 |
| 26-Nov | 321 | 12958 | Easy | 8605 | 66 | Medium | 6986 | 54 | Medium | 5927 | 46 | Hard | 1457 | 11 |
| 3-Dec | 322 | 13425 | Easy | 9058 | 67 | Medium | 8238 | 61 | Medium | 3952 | 29 | Hard | 403 | 3 |
| 10-Dec | Bi 93 | 10918 | Easy | 8643 | 79 | Medium | 3720 | 34 | Medium | 3210 | 29 | Hard | 170 | 2 |
| 10-Dec | 323 | 11415 | Easy | 7791 | 68 | Medium | 5731 | 50 | Medium | 3240 | 28 | Hard | 812 | 7 |
| 17-Dec | 324 | 10854 | Easy | 7563 | 70 | Medium | 5876 | 54 | Hard | 1236 | 11 | Hard | 1713 | 16 |
| 24-Dec | Bi 94 | 8521 | Easy | 6741 | 79 | Medium | 4139 | 49 | Medium | 438 | 5 | Hard | 1221 | 14 |
| 24-Dec | 325 | 9340 | Easy | 6702 | 72 | Medium | 1652 | 18 | Medium | 1369 | 15 | Hard | 333 | 4 |
| 31-Dec | 326 | 10475 | Easy | 7494 | 72 | Medium | 5759 | 55 | Medium | 3781 | 36 | Medium | 3513 | 34 |
| 7-Jan | Bi 95 | 13889 | Easy | 11485 | 83 | Medium | 7839 | 56 | Medium | 6572 | 47 | Hard | 667 | 5 |
| 7-Jan | 327 | 15273 | Easy | 11562 | 76 | Medium | 8353 | 55 | Medium | 3284 | 22 | Hard | 256 | 2 |

Table 8: LeetCode contest statistics. Since there is no commitment required, for each contest, we

focus exclusively on users who have scored nonzero. Based on the statistics above, we measure the human performance on LeetCode problems for each difficulty

Level of Easy, Medium, and Hard as the following: Accepted Users Eproblem∈Level Total Users

Results are shown in the table below. Table 9: Human performance on LeetCode based on contest statistics shown in Table 8.

Level        Easy   Medium  Hard   Overall
Human Accuracy  72.2 %   38.7 %   7.0 %  38.2 %

[p. 112]

C.2 Example of GPT-4 visualizing IMDb data.

GPT-4 plots the network graph with movie titles, writters, and directors as nodes. It spontaneously suggests

coloring the nodes based using community detection algorithms. The outcome plot is interactive, i.e. users

## Links

- Topic: [Code generation](/topics/code-generation.md)
- Continues in: [C.1 Measuring human performance on LeetCode (part 2)](/papers/sparks-of-agi/c-1-measuring-human-performance-on-leetcode-part-2.md)
- Previous section: [B Appendix for multimodal and interdisciplinary composition](/papers/sparks-of-agi/b-appendix-for-multimodal-and-interdisciplinary-composi-part-4.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

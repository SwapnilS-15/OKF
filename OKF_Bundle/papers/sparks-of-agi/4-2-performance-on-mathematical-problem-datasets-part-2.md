---
type: Paper Section
title: "4.2 Performance on mathematical problem datasets (part 2 of 2)"
description: "Sparks of AGI, 4 Mathematical abilities › 4.2 Performance on mathematical problem datasets (part 2 of 2), pp. 36–37."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["4 Mathematical abilities", "4.2 Performance on mathematical problem datasets"]
pages: [36, 37]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=36"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 36–37"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.2 Performance on mathematical problem datasets (part 2 of 2)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 4 Mathematical abilities › 4.2 Performance on mathematical problem datasets · pp. 36–37*

[p. 36]

GPT-4’s accuracy shows a modest improvement over other models, but a manual inspection of GPT-4’s answers on MATH reveals that GPT-4’s errors are largely due to arithmetic and calculation mistakes: the model exhibits large deficiency when managing large numbers or complicated expressions. In contrast, in most cases, the argument produced by ChatGPT is incoherent and leads to a calculation which is irrelevant to the solution of the problem to begin with. Figure 4.3 gives one example which illustrates this difference. We further discuss the issue of calculation errors in Appendix D.1.

[p. 37]

| Error type | Percentage of wrong solutions |
| --- | --- |
| Arithmetic mistakes (including counting) | 68% |
| Misunderstanding the problem statement | 10% |
| Wrong approaches | 22% |

Table 4: Manual inspection of GPT-4 errors in MATH dataset on a random selection of 100 wrong answers. We can see that GPT-4 uses the correct approach on the significant majority of the

questions.
GPT-4 vs ChatGPT
Prompt:
A rain barrel collects water off the roof of a house during three hours of heavy rainfall. The height of the water in
the barrel increases at the rate of r(t) = 4t3e−1.5t
feet per hour, where t is the time in hours since the rain began.
At time t = 1 hour, the height of the water is 0.75 foot. What is the height of the water in the barrel at time t = 2 hours?
GPT-4:
0 (t) = r(t), then F(2) − F(1) is the amount that the height of the water increases
If we can find a function F such that F
from t = 1 to t = 2.
To find such a function F, we can use the technique of integration by parts, which says that if u and v are differentiable
functions, then
Z
Z
udv = uv −
vdu
2dt and v = − 8
Applying this to r(t) = 4t3e−1.5t
3 and dv = 4e−1.5tdt, so that du = 3t
e−1.5t .
, we can choose u = t
Then we have
Z
Z
−1.5t dt = −
e−1.5t −
e−1.5t
4t3
t3
3t2
−
e
dt
2 and dv = − 8
e−1.5tdt, so that du = 2tdtandv =
Simplifying and applying integration by parts again, we can choose u = t
e−1.5t . Then we have
Z
Z
−1.5t dt = −
e−1.5t +
e−1.5t −
e−1.5t
4t3
t3
t2
e
2tdt
ChatGPT:
To find the height of the water in the barrel at time t = 2 hours, we need to find the value of r(2). We can do this by
plugging 2 in for t in the expression for r(t):
−1.5(2) = 32e
−3
r(2) = 4(2)3
e
To find the height of the water in the barrel at time t = 2 hours, we need to add the amount of water collected during
the first hour (0.75 feet) to the amount of waterrorsllected during the second hour (r(2) feet). So, the total height of
the water in the barrel at time t = 2 hours is:
−3 ≈ 0.91feet
0.75 + r(2) = 0.75 + 32e
Therefore, the height of the water in the barrel at time t = 2 hours is approximately 0.91 feet.

Figure 4.3: GPT-4 vs ChatGPT on AP problems. GPT-4 uses a correct approach, but produces a wrong final answer due to a calculation error, whereas ChatGPT produces an incoherent argument.

## Links

- Topic: [Mathematical reasoning](/topics/mathematical-reasoning.md)
- Previous part: [4.2 Performance on mathematical problem datasets (part 1)](/papers/sparks-of-agi/4-2-performance-on-mathematical-problem-datasets-part-1.md)
- Next section: [4.3 Mathematical modeling in various domains](/papers/sparks-of-agi/4-3-mathematical-modeling-in-various-domains-part-1.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

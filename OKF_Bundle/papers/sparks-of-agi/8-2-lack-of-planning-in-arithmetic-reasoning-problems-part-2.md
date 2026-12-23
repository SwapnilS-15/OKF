---
type: Paper Section
title: "8.2 Lack of planning in arithmetic/reasoning problems (part 2 of 2)"
description: "Sparks of AGI, 8 Limitations of autoregressive architecture highlighted by GPT-4 › 8.2 Lack of planning in arithmetic/reasoning problems (part 2 of 2), p. 78."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["8 Limitations of autoregressive architecture highlighted by GPT-4", "8.2 Lack of planning in arithmetic/reasoning problems"]
pages: [78, 78]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=78"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, p. 78"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.2 Lack of planning in arithmetic/reasoning problems (part 2 of 2)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 8 Limitations of autoregressive architecture highlighted by GPT-4 › 8.2 Lack of planning in arithmetic/reasoning problems · p. 78*

[p. 78]

We tested the correctness of the model on 100 samples of the form A ∗ B + C ∗ D = E, where randomly sample the integers B, D from the interval [3, 9] and C, D from an interval [a, b], choosing E so that a solution exists. The results are 32/100 for [0, 9], 25/100 for [10, 19], 22/100 for [20, 49] and 18/100 for [50, 100].

We can see that the accuracy does not drop very much as we increase the range of the numbers, suggesting that it is not the calculation itself that poses a problem for the model, but instead the problem seems to be with the fact that one needs to plan ahead for the solution.

A possible critique of the above examples is that the model has simply not been trained on enough data that involves arithmetic in order to develop the inner mechanisms that would allow it to perform successful ahead-planning. Thus, we next turn to examples which involve English content generation.

## Links

- Previous part: [8.2 Lack of planning in arithmetic/reasoning problems (part 1)](/papers/sparks-of-agi/8-2-lack-of-planning-in-arithmetic-reasoning-problems-part-1.md)
- Next section: [8.3 Lack of planning in text generation](/papers/sparks-of-agi/8-3-lack-of-planning-in-text-generation-part-1.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

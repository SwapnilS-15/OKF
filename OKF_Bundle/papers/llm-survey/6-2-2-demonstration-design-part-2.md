---
type: Paper Section
title: "6.2.2 Demonstration Design (part 2 of 2)"
description: "LLM Survey, 6 UTILIZATION › 6.2 In-Context Learning › 6.2.2 Demonstration Design (part 2 of 2), pp. 50–51."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["6 UTILIZATION", "6.2 In-Context Learning", "6.2.2 Demonstration Design"]
pages: [50, 51]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=50"
    title: "A Survey of Large Language Models, pp. 50–51"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6.2.2 Demonstration Design (part 2 of 2)

*A Survey of Large Language Models › 6 UTILIZATION › 6.2 In-Context Learning › 6.2.2 Demonstration Design · pp. 50–51*

[p. 50]

**Demonstration Order.** LLMs are shown to sometimes suffer from the recency bias, i.e., they are prone to repeat answers that are near the end of demonstrations [481]. Thus, it is important to arrange demonstrations (i.e., task examples) in a reasonable order. Early work proposes several heuristic methods to quickly find a good order. For example, demonstrations can be directly organized according to their similarity to the query in the embedding space [420]: the more similar, the closer to the end. In addition, global and local entropy metrics can be used to score different demonstration orders [425]. To integrate more task information, some recent studies propose to minimize the code length required to compress and transmit task labels, which is inspired by information theory [491]. However, these methods need additional labeled data as the validation set to evaluate the performance of specific demonstration orders. To eliminate this need, the authors in [425] propose

35. When ICL was introduced in the GPT-3’s paper [55], it was

[p. 51]

**In-Context Learning**

**Chain-of-Thought Prompting**

Answer the following mathematical reasoning questions:
Answer the following mathematical reasoning questions:
If you have 12 candies and you give 4 candies to your friend,
Q:
If a rectangle has a length of 6 cm and a width of 3 cm,
Q:
how many candies do you have left?
what is the perimeter of the rectangle?
A:
The answer is 8.
N x
N x
A:
For a rectangle, add up the length and width and double it.
If a rectangle has a length of 6 cm and a width of 3 cm,
So, the perimeter of this rectangle is (6 + 3) x 2 = 18 cm.
Q:
what is the perimeter of the rectangle?
The answer is 18 cm.
A:
The answer is 18 cm.
Q: Sam has 12 marbles. He gives 1/4 of them to his sister.
Q:   Sam has 12 marbles. He gives 1/4 of them to his sister.
How many marbles does Sam have left?
How many marbles does Sam have left?
A: He gives (1 / 4) x 12 = 3 marbles.
A: The answer is 9.        LLM
So Sam is left with 12 – 3 = 9 marbles.
The answer is 9.
: Task description        : Demonstration        : Chain-of-Thought        : Query

Fig. 14: A comparative illustration of in-context learning (ICL) and chain-of-thought (CoT) prompting. ICL prompts LLMs with a natural language description, several demonstrations, and a test query, while CoT prompting involves a series of intermediate reasoning steps in prompts.

to sample the validation data from the LLM itself.

## Links

- Previous part: [6.2.2 Demonstration Design (part 1)](/papers/llm-survey/6-2-2-demonstration-design-part-1.md)
- Next section: [6.2.3 Underlying Mechanism](/papers/llm-survey/6-2-3-underlying-mechanism-part-1.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

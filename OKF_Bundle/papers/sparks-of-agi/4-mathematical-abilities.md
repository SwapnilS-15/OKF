---
type: Paper Section
title: "4 Mathematical abilities"
description: "Sparks of AGI, 4 Mathematical abilities, pp. 30–31."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["4 Mathematical abilities"]
pages: [30, 31]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=30"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 30–31"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4 Mathematical abilities

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 4 Mathematical abilities · pp. 30–31*

[p. 30]

In this section we begin to assess how well GPT-4 can express mathematical concepts, solve mathematical problems and apply quantitative reasoning when facing problems that require mathematical thinking and model-building. We demonstrate that GPT-4 represents a jump in that arena too with respect to previous LLMs, even when compared to specially fine-tuned for math models such a Minerva. As it seems, however, GPT-4 is still quite far from the level of experts, and does not have the capacity required to conduct mathematical research.

The reader is called into caution that interpreting the results in this section correctly is a difficult exercise.

As we will see, GPT-4 can answer difficult (indeed, competitive) high-school level math questions, and can sometimes engage in meaningful conversation around advanced math topics. Yet, it can also make very basic mistakes and occasionally produce incoherent output which may be interpreted as a lack of true understanding.

Its mathematical knowledge and abilities can depend on the context in a seemingly arbitrary way. While it is tempting to evaluate GPT-4’s mathematical abilities using the same criteria used to assess human abilities (e.g., solving standard examination questions), in light of the above, this will not provide a complete picture of the model’s abilities. In order to really understand the model’s capabilities, we will need to break down “mathematical abilities” into various sub-components and evaluate GPT-4’s performance in each area. Throughout this section, we will use specific examples and discussions to illustrate the model’s strengths and weaknesses, and attempt to pinpoint the possible underlying reasons for these discrepancies. To give the reader a first impression regarding GPT-4’s performance in mathematical problem solving,

consider the example in Figure 4.1.

GPT-4 vs ChatGPT

Prompt: Within the duration of one year, a rabbit population first multiplies itself by a factor a and on the last day of the year b rabbits are taken by humans for adoption. Supposing that on first day of the first year there are x rabbits, we know that exactly 3 years afterwards there will be a population of 27x − 26 rabbits. What are the values of a and b?

GPT-4:

ChatGPT:

Let’s call the rabbit population after one year y. We know that y = ax − b. After two years, the population will be ay − b = a(ax − b) − b = a2x − ab − b. After three years, the population will be a(a2x − ab − b) − b = ax − ab − ab − b. We are given that this is equal to 27x − 26, so we have the equation:

We can rewrite this equation as:

Let n be the total number of rabbits at the end of the first year. Then,

n = ax

At the end of the third year, there will be 27x − 26 rabbits. Therefore,

Now we can factor out an x on the left side and a b on the right side:

Expanding the left side of the

We can see that a = 3 is a solution for the left side of the equation, so we can substitute that in:

This simplifies to:

ax − (a + a + a + 1)bx

. . .

Solving for b, we find that b = 2. So a = 3 and b = 2 are the values we are looking for.

Figure 4.1: GPT-4 vs ChatGPT on a simple math question composed by the authors of the paper.

In order to solve the above question, one needs to first come up with the correct expression for the annual

The question in the example was written by the authors rather than being taken from an online source. This was done to

ensure that the model is unlikely to have “memorized” the answer.

[p. 31]

population change, use it to obtain a recurrence relation which leads to a system of equations, and finally solve the system of two equations. GPT-4 successfully arrives at the solution and produces a (mostly) sound argument. By comparison, across several independent attempts, ChatGPT consistently fails to implement any of the above steps, producing a nonsensical argument which results in an incorrect answer.

## Links

- Topic: [Mathematical reasoning](/topics/mathematical-reasoning.md)
- Subsection: [4.1 A mathematical conversation with GPT-4](/papers/sparks-of-agi/4-1-a-mathematical-conversation-with-gpt-4.md)
- Subsection: [4.2 Performance on mathematical problem datasets](/papers/sparks-of-agi/4-2-performance-on-mathematical-problem-datasets-part-1.md)
- Subsection: [4.3 Mathematical modeling in various domains](/papers/sparks-of-agi/4-3-mathematical-modeling-in-various-domains-part-1.md)
- Subsection: [4.4 Higher-level mathematics](/papers/sparks-of-agi/4-4-higher-level-mathematics-part-1.md)
- Previous section: [3.2 Understanding existing code](/papers/sparks-of-agi/3-2-understanding-existing-code-part-3.md)
- Next section: [4.1 A mathematical conversation with GPT-4](/papers/sparks-of-agi/4-1-a-mathematical-conversation-with-gpt-4.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

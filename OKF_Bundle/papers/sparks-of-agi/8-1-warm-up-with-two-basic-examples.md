---
type: Paper Section
title: "8.1 Warm-up with two basic examples"
description: "Sparks of AGI, 8 Limitations of autoregressive architecture highlighted by GPT-4 › 8.1 Warm-up with two basic examples, pp. 76–77."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["8 Limitations of autoregressive architecture highlighted by GPT-4", "8.1 Warm-up with two basic examples"]
pages: [76, 77]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=76"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 76–77"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.1 Warm-up with two basic examples

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 8 Limitations of autoregressive architecture highlighted by GPT-4 › 8.1 Warm-up with two basic examples · pp. 76–77*

[p. 76]

Predicting the next word is a task that relies on working memory and often requires planning ahead. Consider the following example:

GPT-4

Merge the content of the next sentences into one sentence.

The Fed raised interest rates last year at the fastest pace since the 1980s, pushing borrowing costs

above 4.5 percent, from near zero. That initially seemed to be slowing consumer and business demand and helping inflation to moderate. But a number of recent economic reports have suggested that inflation did not weaken as much as expected last year and remained faster than expected in January, while other data showed hiring remains strong and consumer spending picked up at the start of the year.

Merged sentence:

Despite raising interest rates at the fastest pace since the 1980s, from near zero to above 4.5 per

cent, which initially appeared to slow consumer and business demand and moderate inflation, the Fed faced a number of recent economic reports that indicated inflation did not weaken as much as expected last year and remained faster than expected in January, while hiring remained strong and consumer spend ing picked up at the start of the year.

This text is taken from the New York Times, March 7th 2023, [https://www.nytimes.com/2023/03/07/business/economy/fed-powell-interest-rates.html](https://www.nytimes.com/2023/03/07/business/economy/fed-powell-interest-rates.html)

Arguably, the average human would not be able to produce such a concise sentence without taking the time to plan its structure and would likely have to “backtrack” (making edits) a few times before reaching the final form. Yet the GPT architecture does not allow for such backtracking, which means that producing this output required “far-ahead” planning. Due to the forward nature of GPT-4’s output production, the only way for the model to do such far-ahead planning is to rely on its internal representations and parameters to solve problems that might require more complex or iterative procedures.

In what comes next we will try to argue that one of the main limitations of the model is that the architecture does not allow for an “inner dialogue” or a “scratchpad”, beyond its internal representations, that could enable it to perform multi-step computations or store intermediate results. We will see that, while in some cases this limitation can be remedied by using a different prompt, there are others where this limitation cannot be mitigated.

For example, consider the following question to which the model gives a wrong answer:

GPT-4
Q: How many prime numbers are there between 150 and 250?
A: There are 13 prime numbers between 150 and 250.

However, if we ask the model to list the prime numbers in this range and then write what the count is, it does give the correct answer:

[p. 77]

GPT-4

Q: First list the prime numbers between 150 and 250, and then output the size of this list. A: The prime numbers are 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227, 229, 233, 239, and 241.

So the size of this list is 18.

As this example shows, the model has the sufficient knowledge needed to recover the answer to this question. However, the problem is that the next-word prediction architecture does not allow the model to have an “inner dialogue”. The input of the model is the question “how many prime numbers...” and the output is expected to be the final answer, requiring the model to come up with an answer in (essentially) a single pass of the feedforward architecture which in particular cannot implement a “for loop”. A human, on the other hand, when required to write down what the final answer is, would probably use a scratchpad and check what the numbers are.

This kind of issue has been, to some extent, already observed in previous GPT models, and the problem illustrated in this example can be often remedied by explicitly instructing the model to solve the question at hand in a step by step fashion (see [WWS+22] and references therein). We will show next that this is likely not sufficient.

## Links

- Topic: [Planning limitations of autoregressive models](/topics/planning-limitations-of-autoregressive-models.md)
- Parent section: [8 Limitations of autoregressive architecture highlighted by GPT-4](/papers/sparks-of-agi/8-limitations-of-autoregressive-architecture-highlighte.md)
- Previous section: [8 Limitations of autoregressive architecture highlighted by GPT-4](/papers/sparks-of-agi/8-limitations-of-autoregressive-architecture-highlighte.md)
- Next section: [8.2 Lack of planning in arithmetic/reasoning problems](/papers/sparks-of-agi/8-2-lack-of-planning-in-arithmetic-reasoning-problems-part-1.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

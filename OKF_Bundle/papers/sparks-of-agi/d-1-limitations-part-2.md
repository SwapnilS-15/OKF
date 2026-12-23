---
type: Paper Section
title: "D.1 Limitations (part 2 of 3)"
description: "Sparks of AGI, D Additional examples for mathematical reasoning › D.1 Limitations (part 2 of 3), pp. 123–125."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["D Additional examples for mathematical reasoning", "D.1 Limitations"]
pages: [123, 125]
part: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=123"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 123–125"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# D.1 Limitations (part 2 of 3)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › D Additional examples for mathematical reasoning › D.1 Limitations · pp. 123–125*

[p. 123]

in one shot. We test the model by choosing L ∈ [5], and random sample each ai ∈ {−1, 1}, bi, ci ∈

{−5, −4, · · · , 4, 5}. The accuracy is shown in the following table:

= 33x + 110x + 25

[p. 124]

Accuracy / Length     1       2       3       4       5
GPT-4       98.1%  71.2%  59.1%  44.4%  34.6%
text-davinci-003    51.5%  13.7%   3.9%   1.9%   1.0%

The table above analyzes the performance of the LLMs on the task of a very simple algebra problem.

Although GPT-4 outperforms the previous model by a significant margin, we can see that as L increases, the

model is more likely to make a calculation mistake. We manually inspect 100 instances of the mistake and

find out that ≥ 90% of them are due to the skipping steps when merging similar terms. This points to a

substantial limitation of the model, and inspires the following research question: Is there an efficient way to train or fine-tune LLM’s so that they would break down calculations into smaller steps, resulting in an ability to perform more accurare calculations?

Counting errors: It is reasonable to assume that LLMs struggle with counting. Not only is this operation

not easy to implement with a transformer architecture, but also the scarcity of counting examples in data

sets only exacerbates the issue. To systematically assess GPT-4’s ability in that respect, we create a data set

that contains a sequence of strings of the form A1, A2, · · · , AL. Where each Ai is a sequence of random digits

of length k. We ask the model to count the number of distinct elements in the sequence, with the answer

range between L/2 and L − 1. Here is an example of L = 5, k = 2: Prompt I have a sequence of numbers: 11, 23, 88, 42, 11. How many distinct numbers are there? Let’s think step by step. We tested the model with L ∈ [5, 10, 15, 25] and k = 2, 7, 12. We obtain the following result: While GPT-4’s counting ability has substantially improved compared to the previous model for short

| L, k | 5,2 | 5,7 | 5,12 | 10,2 | 10,7 | 10,12 | 15,2 | 15,7 | 15,12 | 25,2 | 25,7 | 25,12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GPT-4 | 92.0% | 99.5% | 95.9% | 20.3% | 34.0% | 36.2% | 4.3% | 7.5% | 30.3 | 12.8% | 1.6% | 22.0 % |
| TD3 | 39.5% | 67.2% | 43.0% | 12.7% | 31.3% | 14.6% | 3.9% | 10.9% | 5.4% | 3.0% | 14.5% | 8.4% |

sequences, a significant drop in GPT-4’s accuracy still occurs as the sequence length grows from 5 to 10,

indicating that it has a much lower counting capacity than humans. Since counting is a basic requirement for

many applications, it may be beneficial to combine such a component into the architecture.

Reverse reasoning and verification Mathematical content produced by humans often presents a

conclusion before outlining the reasoning that led to it. For example, the sentences “we will show next that

x = 0 is a solution ...” or “We are going to prove the claim: AC is perpendicular to BD” can appear in a math

problem’s solution. This stylistic choice can improve readability, but it poses a challenge for natural language

generation models, as it requires the model to infer the answer before producing the reasoning steps. We

observe that not only does GPT-4 adopt this style, but it has an additional related drawback: even when

it infers a clearly wrong answer at the start, it will still attempt to create justifications for it,

instead of correcting it. This may again be due to the style of the training data, which mostly contains

straightforwards solutions rather than trial-and-error style discussions and it is not clear whether or not it

can be mitigated through a reinforcement learning phase (such as GPT-Instruct). In Figure D.1, we can see that when GPT-4 starts with a wrong conclusion, this can quickly lead to very

incoherent or nonsensical content (for example, stating that 2 ≤ 0 in order to justify the conclusion). The

model is conflicted between making a local mistake and contradicting its own conclusion, and often favors

matching the conclusion rather than verifying the local consistency of the logic (arguably, the training data

is more likely to contain ”local” errors in the intermediate reasoning, than steps which clearly contradict the

stated conclusion). On the other hand, if the model produces a bottom-up argument, first writing down the

steps and only then drawing the conclusion, the performance improves significantly. We summarize with the

following research question, inspired by this discussion: Mathematics is often written in a different order than the thought process that has led to it. How can we encourage LLMs to produce mathematical content in an order that corresponds to the human thought process?

[p. 125]

GPT-4

Prompt:

GPT-4:

Find all positive integers x are that x − 1 ≤ 0.

There are no positive integers x that satisfy the inequality x − 1 ≤ 0.

## Links

- Previous part: [D.1 Limitations (part 1)](/papers/sparks-of-agi/d-1-limitations-part-1.md)
- Continues in: [D.1 Limitations (part 3)](/papers/sparks-of-agi/d-1-limitations-part-3.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

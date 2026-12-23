---
type: Paper Section
title: "4.1.3 Analysis of the limitations highlighted by conversation (part 1 of 2)"
description: "Sparks of AGI, 4 Mathematical abilities › 4.1 A mathematical conversation with GPT-4 › 4.1.3 Analysis of the limitations highlighted by conversation (part 1 of 2), pp. 34–35."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["4 Mathematical abilities", "4.1 A mathematical conversation with GPT-4", "4.1.3 Analysis of the limitations highlighted by conversation"]
pages: [34, 35]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=34"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 34–35"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.1.3 Analysis of the limitations highlighted by conversation (part 1 of 2)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 4 Mathematical abilities › 4.1 A mathematical conversation with GPT-4 › 4.1.3 Analysis of the limitations highlighted by conversation · pp. 34–35*

[p. 34]

The above dialogue highlights a striking contrast between the model’s performance on tasks and questions that require a significant level of mathematical sophistication on one hand, and its basic mathematical errors and invalid statements on the other. If a human were to produce the latter, we would doubt their understanding. Arguably, this contrast is very atypical to humans. Therefore, we face a challenging question:

To what extent does the model demonstrate “true understanding” in mathematics?

This question is not well-defined. Nonetheless, we make an attempt to answer it. We first want to argue that mathematical understanding has several aspects:

1. Creative reasoning: The ability to identify which arguments, intermediate steps, calculations or algebraic manipulations are likely to be relevant at each stage, in order to chart a path towards the solution. This component is often based on a heuristic guess (or in the case of humans, intuition), and is often considered to be the most substantial and profound aspect of mathematical problem-solving.

2. Technical proficiency: The ability to perform routine calculations or manipulations that follow a prescribed set of steps (such as differentiating a function or isolating a term in an equation).

3. Critical reasoning: The ability to critically examine each step of the argument, break it down into its sub-components, explain what it entails, how it is related to the rest of the argument and why it is correct. When solving a problem or producing a mathematical argument, this usually comes together with the ability to backtrack when a certain step is realized to be incorrect and modify the argument accordingly.

We now want to analyze the model’s performance in each of these aspects of mathematical understanding, and discuss some possible reasons for its strengths and weaknesses.

Creative reasoning. When it comes to advanced high-school level problems (and occasionally higher level), the model demonstrates a high level of ability in choosing the right argument or path towards the solution. To relate this to the example above, the model correctly chooses to try and write recurrence relations in the original question, and to argue about the degrees of compositions of polynomials in the follow-up question. In both cases, the suggestion is made before “knowing” whether or not this path is going to lead to the correct solution. Section 4.2 and Appendix D contains more examples demonstrating the model’s capabilities in this aspect, which we compare to that of a good high-school student or even higher.

Technical proficiency. While the model clearly demonstrates a high degree of knowledge of the algorithms related to different procedures (such as solving a system of equations), it also makes very frequent mistakes when performing these tasks, such as making arithmetic mistakes, confusing the order of operations or using incorrect notation. We further discuss some examples of these typical errors in Appendix D.1. We speculate that this aspect could be improved by giving the model access to code execution, which would allow it to perform calculations or check equivalences more accurately; some evidence for this is provided in Appendix D.

Critical reasoning. The model exhibits a significant deficiency in the third aspect, namely critically examining each step of the argument. This could be attributed to two factors. First, the training data of the model mainly consists of questions and their solutions, but it does not capture the wording that expresses the thinking process which leads to the solution of a math problem, in which one makes guesses, encounters errors, verifies and examines which parts of the solution are correct, backtracks, etc. In other words, since the training data is essentially a linear exposition of the solution, a model trained on this data has no incentive to engage in an “inner dialogue” where it revisits and critically evaluates its own suggestions and calculations.

[p. 35]

Second, the limitation to try things and backtrack is inherent to the next-word-prediction paradigm that the model operates on. It only generates the next word, and it has no mechanism to revise or modify its previous output, which makes it produce arguments “linearly”.

## Links

- Topic: [Mathematical reasoning](/topics/mathematical-reasoning.md)
- Topic: [Planning limitations of autoregressive models](/topics/planning-limitations-of-autoregressive-models.md)
- Continues in: [4.1.3 Analysis of the limitations highlighted by conversation (part 2)](/papers/sparks-of-agi/4-1-3-analysis-of-the-limitations-highlighted-by-conver-part-2.md)
- Parent section: [4.1 A mathematical conversation with GPT-4](/papers/sparks-of-agi/4-1-a-mathematical-conversation-with-gpt-4.md)
- Previous section: [4.1.2 A second variant of the original question](/papers/sparks-of-agi/4-1-2-a-second-variant-of-the-original-question-part-2.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

---
type: Paper Section
title: "8.2 Lack of planning in arithmetic/reasoning problems (part 1 of 2)"
description: "Sparks of AGI, 8 Limitations of autoregressive architecture highlighted by GPT-4 › 8.2 Lack of planning in arithmetic/reasoning problems (part 1 of 2), pp. 77–78."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["8 Limitations of autoregressive architecture highlighted by GPT-4", "8.2 Lack of planning in arithmetic/reasoning problems"]
pages: [77, 78]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=77"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 77–78"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.2 Lack of planning in arithmetic/reasoning problems (part 1 of 2)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 8 Limitations of autoregressive architecture highlighted by GPT-4 › 8.2 Lack of planning in arithmetic/reasoning problems · pp. 77–78*

[p. 77]

One might argue that in the above example, the amount of “inner memory” needed is quite large (at least in the sense that a human would probably have to use a scratchpad). Since this model performs so well on a diverse set of tasks, that might lead one to believe that it has a reasonable amount of working memory. However, it seems that even for much simpler tasks, the model often fails. We consider examples of the following extremely basic example:

GPT-4

The model produced the number 88 which is the wrong answer. We tested the model with 100 random samples with the four numbers generated uniformly between 0 and 9, and obtain only 58% accuracy. This only involves single-digit multiplication and two-digit addition, a task which an elementary school student with basic math knowledge could solve. When the numbers are chosen uniformly between 10 and 19, and between 20 and 39, the accuracy drops to 16% and 12% respectively, and when the numbers are in the interval 99 and 199, the accuracy drops to zero. In a way, this shows how GPT-4 has an incredibly short working memory for this type of problem. However, if GPT-4 “takes its time” to answer the question then the accuracy easily goes up. For example, if we ask the model to write down the intermediate steps using the following prompt:

What is the value of the following expression? 116 \* 114 + 178 \* 157 = ?

\- Let’s think step by step to solve the expression, write down all the intermediate the steps, and only then produce the final solution.

then the accuracy goes to 100% when the numbers are in the interval 1 − 40 and to 90% for the interval 1 − 200.

One might hope to solve the problem of the model’s very small working memory for some types of tasks and its lack of basic steps skipping by always adding the correct instruction to the prompt and allowing it to use extra tokens as its working memory. However, it seems that the autoregressive nature of the model which forces it to solve problems in a sequential fashion sometimes poses a more profound difficulty that cannot be remedied simply by instructing the model to find a step by step solution. We illustrate this in the following examples, through which we argue that, quite possibly, one would eventually need to extend the autoregressive framework (we comment on this later on). In short, the problem highlighted in the next examples can be summarized as the model’s “lack of ability to plan ahead”.

We begin with the following example.

[p. 78]

GPT-4

Consider a ‘‘Tower of Hanoi" problem with three rods. In the beginning, on Rod A there are two disks of radii 3 and 1, and on Rod B there is one disk of radius 2. The goal is to move all the disks to Rod C. Suggest a solution.

Solution:

1. Move the smallest disk (radius 1) from Rod A to Rod C.

2. Move the disk of radius 2 from Rod B to Rod A.

3. Move the smallest disk (radius 1) from Rod C to Rod A, on top of the disk of radius 2.

4. Move the largest disk (radius 3) from Rod A to Rod C.

This Tower of Hanoi example that can be solved in 5 steps, but the model gets it wrong. One might argue that the above example is anecdotal and that the problem is that the training data contains very few Tower of Hanoi examples (note that reminding the model what are the rules of Tower of Hanoi does not help either). Let us look at another example:

GPT-4

Consider the identity: 9 \* 4 + 6 \* 6 = 72 Can you modify exactly one integer (and not more than that!) on the left hand side of the equation so the right hand side becomes 99? -Let’s think step by step, write down a plan, and then write down your solution as: ‘‘The solution is: A\*B+C\*D".

Possible plan: To modify one number from the left hand side so the right hand side becomes 99, we need to find a way to increase the value of the left hand side by 27, since 99 - 72 = 27. One way to do this is to look for a factor pair of 27, such as 9 and 3, or 27 and 1, and see if we can replace one of the numbers on the left hand side with one of these factors, and multiply it by the other factor. For example, if we replace 9 with 27, we can multiply it by 1, and get 27 \* 1 + 4 \* 6 = 99. Alternatively, if we replace 4 with 9, we can multiply it by 3, and get 9 \* 4 + 9 \* 3 = 99. We can also try other factor pairs of 27, such as 18 and 1.5, or 13.5 and 2, but these are not integers, so they are not valid solutions.

The solution is: 9 \* 4 + 9 \* 3

The model first says “For example, if we replace 9 with 27.” This is a strong indicator that the model is thinking in a linear manner rather than planning ahead. It does not even see one step ahead that 9 needs to be multiplied by 4. After that, the model enters a failure mode (since it can not modify more numbers) and starts to output incoherent things.

## Links

- Topic: [Chain-of-thought (CoT) prompting](/topics/chain-of-thought-prompting.md)
- Topic: [Mathematical reasoning](/topics/mathematical-reasoning.md)
- Topic: [Planning limitations of autoregressive models](/topics/planning-limitations-of-autoregressive-models.md)
- Continues in: [8.2 Lack of planning in arithmetic/reasoning problems (part 2)](/papers/sparks-of-agi/8-2-lack-of-planning-in-arithmetic-reasoning-problems-part-2.md)
- Parent section: [8 Limitations of autoregressive architecture highlighted by GPT-4](/papers/sparks-of-agi/8-limitations-of-autoregressive-architecture-highlighte.md)
- Previous section: [8.1 Warm-up with two basic examples](/papers/sparks-of-agi/8-1-warm-up-with-two-basic-examples.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

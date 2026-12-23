---
type: Paper Section
title: "D.1 Limitations (part 1 of 3)"
description: "Sparks of AGI, D Additional examples for mathematical reasoning › D.1 Limitations (part 1 of 3), pp. 122–123."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["D Additional examples for mathematical reasoning", "D.1 Limitations"]
pages: [122, 123]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=122"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 122–123"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# D.1 Limitations (part 1 of 3)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › D Additional examples for mathematical reasoning › D.1 Limitations · pp. 122–123*

[p. 122]

While GPT-4 has made some strides in solving math problems, it is not yet a perfect system. While some

failures to arrive at correct solutions can result from a lack of comprehension, many others can be traced to

more localized mistakes. Such mistakes can typically be ascribed to one of a few categories, such as errors

in attention or arithmetic. Below, we highlight and discuss (in a non-exhaustive way) some of the typical

categories of mistakes which are frequently encountered when solving math problems.

Arithmetic mistakes: While GPT-4 outperforms older models in terms of making fewer arithmetic

mistakes, it still struggles with these types of errors, regardless of whether it is working with concrete numbers

or abstract expressions. An important observation is that GPT-4 is more prone to arithmetic mistakes when it skips over steps

in the calculation rather than breaking it down into smaller steps. To illustrate this, consider the following

example: GPT-4 Expanding the squares, we get: Simplifying and collecting like terms, we get: −12x + 34x + 12 = 0 In this example, the equation produced contains an error. On the other hand, if we prompt the model to

break down the calculation into smaller steps, it arrives at a correct solution: GPT-4 Prompt: x + 10x + 25 − 2x + 7 = 4x − 16x + 16 + 9x − 12x + 4 − 8x + 7. Simplify the equation, try to move each term step by step. Combine like terms on the left side: x + 8x + 32 = 4x − 16x + 16 + 9x − 12x + 4 − 8x + 7 Combine like terms on the right side: x + 8x + 32 = 13x − 36x + 27 Subtract x from both sides: 8x + 32 = 12x − 36x + 27 Subtract 8x from both sides: 32 = 12x − 44x + 27 Subtract 32 from both sides: 0 = 12x − 44x − 5 These examples highlight a very common issue where performing several atomic manipulations in one step

of the calculation leads to an error (this issue is well-known in the literature and also discussed in section

8). Since it is common for online mathematics sources to omit calculation steps (with an expectation that

the reader can fill them in), it is not surprising that an autoregressive model trained this data will develop a

tendency to do this as well. One might have hoped that this issue can be completely mitigated by simply prompting the model to

“think step by step”. However, it is not always clear from the context what that instruction means, as

highlighted by the following example:

[p. 123]

GPT-4

Prompt:

If Alice has x apples, Bob and Bilbo also have x apples. Suppose Alice gets 5 more apples, and then square her number of apples, then she loses 2x apple and buys another 7 apples. Suppose Bob double the apple then lose 4, and then Bob squares his number of apples. Suppose Bilbo triples the apple and loss 2, and then he also squares his number of apples. Now, Bob and Bilbo combine their apples together, and then loses 8x apple and buys 7 apples. They have the same amount of Apple as Alice now. What is x? **Let’s think step by step.** GPT-4: Alice has x + 5 apples, then she squares it, so she has (x + 5) apples, then she loses 2x apples, so she has (x + 5) − 2x apples, then she buys 7 apples, so she has (x + 5) − 2x + 7 apples. Bob has x apples, then he doubles it, so he has 2x apples, then he loses 4 apples, so he has 2x − 4 apples, then he squares it, so he has (2x − 4) apples. Bilbo has x apples, then he triples it, so he has 3x apples, then he loses 2 apples, so he has 3x − 2 apples, then he squares it, so he has (3x − 2) apples. Bob and Bilbo combine their apples, so they have (2x − 4) + (3x − 2) apples, then they lose 8x apples, so they have (2x − 4) + (3x − 2) − 8x apples, then they buy 7 apples, so they have (2x − 4) + (3x − 2) − 8x + 7 apples. They have the same amount of apples as Alice, so we can set up an equation: Expanding the squares and simplifying, we get: Collecting like terms, we get: 12x − 34x − 20 = 0 To systematically test such calculation errors, we create the following synthetic task: We ask the model

to write Pi∈[L] ai(bix + ci) as ax + bx + c and calculate |a| + |b| + |c|. The prompt looks like: GPT-4 Prompt: Problem: Write the expression: +(5x − 5) + (3x + 5) + (3x + 5) − (3x − 5) − (1x − 5) as ax2 + bx + c, what is abs(a) + abs(b) + abs(c)? Let’s think step by step. **Try to write all the intermediate steps! Try to be careful about plus-minus signs! Try to merge the like terms one by one!** GPT-4: First, we can expand the squares using the formula (a + b) = a + 2ab + b and (a − b) = a − 2ab + b. We get: +(5x − 5) + (3x + 5) + (3x + 5) − (3x − 5) − (1x − 5) = (25x − 50x + 25) + (9x + 30x + 25) + (9x + 30x + 25) − (9x − 30x + 25) − (x − 10x + 25) Next, we can combine the like terms by adding or subtracting the coefficients of the same powers of x. We get: = (25 + 9 + 9 − 9 − 1)x + (−50 + 30 + 30 − (−30) − 10)x + (25 + 25 + 25 − 25 − 25) We can see that the model is still likely to skip steps even if we ask it not to merge like terms

## Links

- Continues in: [D.1 Limitations (part 2)](/papers/sparks-of-agi/d-1-limitations-part-2.md)
- Previous section: [C.7 Testing GPT-4’s ability to execute (pseudo) code](/papers/sparks-of-agi/c-7-testing-gpt-4s-ability-to-execute-pseudo-code.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

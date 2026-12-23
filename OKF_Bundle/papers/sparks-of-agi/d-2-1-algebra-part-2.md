---
type: Paper Section
title: "D.2.1 Algebra (part 2 of 2)"
description: "Sparks of AGI, D Additional examples for mathematical reasoning › D.2 Further examples › D.2.1 Algebra (part 2 of 2), p. 130."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["D Additional examples for mathematical reasoning", "D.2 Further examples", "D.2.1 Algebra"]
pages: [130, 130]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=130"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, p. 130"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# D.2.1 Algebra (part 2 of 2)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › D Additional examples for mathematical reasoning › D.2 Further examples › D.2.1 Algebra · p. 130*

[p. 130]

If sin(a + b) = x and cos(a) = y, what is sin(a − b) in terms of x, y assuming sin(a), sin(b), cos(a), cos(b) are all positive? There are a couple of ways to approach this problem, but one possible method is to use the sum and difference formulas for sine and cosine and the Pythagorean identity 1 = sin(t) + cos(t) for any angle t. Here are the steps: - Start with the given equation sin(a + b) = x and apply the sum formula: sin(a + b) = sin(a) cos(b) + cos(a) sin(b) = x - Rearrange the equation to isolate sin(b): sin(b) = (x − sin(a) cos(b))/ cos(a) - Use the Pythagorean identity to find cos(b) in terms of sin(b): cos(b) = 1 − sin(b) = 1 − ((x − sin(a) cos(b))/ cos(a)) - Simplify the expression for cos(b) by multiplying both sides by cos(a) and expanding the square: cos(a) cos(b) = cos(a) − (x − sin(a) cos(b)) = cos(a) − x + 2x sin(a) cos(b) − sin(a) cos(b) - Collect the terms with cos(b) on one side and factor out cos(b): cos(b)(cos(a) + sin(a)) = cos(a) − x + 2x sin(a) cos(b) - Use the Pythagorean identity again to simplify the factor cos(a) + sin(a) = 1: cos(b) = (cos(a) − x + 2x sin(a) cos(b))/(cos(a) + sin(a)) = (cos(a) − x + 2x sin(a) cos(b))/1 - Rearrange the equation to isolate cos(b): cos(b) − 2x sin(a) cos(b) + x − cos(a) = 0 - Use the quadratic formula to solve for cos(b): cos(b) = (2x sin(a) ± p(2x sin(a))2 − 4(1)(x2 − cos2(a)))/(2(1)) = - Since we are assuming cos(b) is positive, we choose the positive sign for the square root: cos(b) = - Now we have expressions for both sin(b) and cos(b) in terms of x, y, and sin(a), so we can use the difference formula for sine to find sin(a − b): sin(a − b) = sin(a) cos(b) − cos(a) sin(b) - Substitute the expressions for sin(b) and cos(b) and simplify: sin(a−b) = sin(a)(x sin(a)+pcos2(a) − x + x sin(a))−... ChatGPT: To find sin(a − b) in terms of x, y assuming sin(a), sin(b), cos(a), cos(b) are all positive, we can use the identity: Since sin(a) and cos(a) are both positive, we can substitute the given value of x for sin(a + b) and the given value of y for cos(a) to get: This gives us an expression for sin(a − b) in terms of x, y. In the above, both models reach an incorrect answer. The argument by GPT-4 is based on correct

reasoning but has several calculation mistakes, whereas the argument by ChapGPT contains mostly invalid

reasoning steps.

## Links

- Previous part: [D.2.1 Algebra (part 1)](/papers/sparks-of-agi/d-2-1-algebra-part-1.md)
- Next section: [D.2.2 Geometry](/papers/sparks-of-agi/d-2-2-geometry-part-1.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

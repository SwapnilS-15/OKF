---
type: Paper Section
title: "D.2.3 Calculus (part 1 of 2)"
description: "Sparks of AGI, D Additional examples for mathematical reasoning › D.2 Further examples › D.2.3 Calculus (part 1 of 2), pp. 133–136."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["D Additional examples for mathematical reasoning", "D.2 Further examples", "D.2.3 Calculus"]
pages: [133, 136]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=133"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 133–136"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# D.2.3 Calculus (part 1 of 2)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › D Additional examples for mathematical reasoning › D.2 Further examples › D.2.3 Calculus · pp. 133–136*

[p. 133]

The next exercise, which involves the calculation of an integral, is typical of undergraduate calculus classes

in STEM subjects.

[p. 134]

GPT-4 vs ChatGPT

Prompt:

GPT-4:

What is the intergal of ln(cos(x)) − x tan(x)? We can split the integral of ln(cos(x)) − x tan(x) into two parts: To find the first part, we can use integration by parts, which states that: Let u = ln(cos(x)) and dv = dx. Then du = −cos(x) sin(x) dx = − tan(x)dx and v = x. Substituting these into the formula, we get: So the first part is equal to the second part plus x ln(cos(x)). This means we can simplify the original integral as: where C is an arbitrary constant of integration. Therefore, the answer is: ChatGPT: To find the indefinite integral of ln(cos(x)) − x tan(x), we can use the following steps: Use the identity tan(x) = sin(x) to rewrite the expression as ln(cos(x)) − xcos(x) . sin(x) cos(x) sin(x) Use the identity ln(ab) = ln(a) + ln(b) to rewrite the expression as ln(cos(x)) − ln(cos(x)) − xcos(x) . Combine the two logarithms using the identity ln(a) − ln(b) = ln a to get ln cos(x) − xsin(x) . b cos(x) cos(x) Simplify the fraction cos(x) to get ln(1) − xcos(x) sin(x) . cos(x) sin(x) Use the identity ln(1) = 0 to simplify the expression to 0 − xcos(x) . Use the identity ln(a) = n ln(a) to rewrite the expression as −x ln(cos(x)). Use the identity ln(cos(x)) = ln(| cos(x)|) + i Arg(cos(x)) to rewrite the expression as −x(ln(| cos(x)|) + i Arg(cos(x))). The indefinite integral of ln(cos(x)) − x tan(x) is therefore −x(ln(| cos(x)|) + i Arg(cos(x))) + C, where C is a constant of integration. GPT-4 applies the integration by parts technique, which is based on a successful decision of splitting the

integral into two parts, reaching a correct solution. ChatGPT applied several identities without an apparent

purpose, makes several mistakes on the way and arrives at a wrong result. We continue to another typical college-level calculus example, which deals with the differentiation of an

implicit function.

[p. 135]

GPT-4 vs ChatGPT

Prompt:

GPT-4:

If xy = ln(x + y), what is dy dx ? There are different methods to find dy it. Here are the steps: ln(u) = u/u. - Use the product rule to expand dxy - Substitute the expression for dxy - Solve for dy dx by dividing both sides by the coefficient of dy ChatGPT: multiplied by the derivative of u with respect to x. 1/u, since the derivative of ln(u) is 1/u. of y with respect to x is: dy dx = (1/u) × (1) = 1

dx , but one possible way is to use implicit differentiation. Implicit differentiation is a technique that allows us to differentiate both sides of an equation with respect to x, and then solve for dy dx by isolating - Differentiate both sides of the equation with respect to x, using the product rule, the chain rule, and the derivative of dxy = dx dx = xy + xy. xy + xy = y + dx . dy dx from step 1 into the equation from step 2 and simplify. dy 1−xy−y 2 dx . dx = x+xy−1 To find the derivative of y with respect to x, we can use the chain rule. The chain rule states that if y is a function of u, and u is a function of x, then the derivative of y with respect to x is equal to the derivative of y with respect to u In this case, we can let u = x + y. Then y is a function of u, since y = ln(u). The derivative of y with respect to u is The derivative of u with respect to x is 1, since u = x + y and the derivative of a constant is 0. Therefore, the derivative x+y GPT-4 correctly applies implicit differentiation, which accounts for the dependency of the derivatives in

and continues with a mostly incoherent argument.

y and x. ChatGPT’s response starts with ”we can use the chain rule”, which is irrelevant to this question, The last question in this subsection is an exercise in calculus of variations (typically taught in first year

undergraduate in STEM subjects):

[p. 136]

GPT-4 vs ChatGPT

Prompt:

GPT-4:

## Links

- Continues in: [D.2.3 Calculus (part 2)](/papers/sparks-of-agi/d-2-3-calculus-part-2.md)
- Parent section: [D.2 Further examples](/papers/sparks-of-agi/d-2-further-examples.md)
- Previous section: [D.2.2 Geometry](/papers/sparks-of-agi/d-2-2-geometry-part-2.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

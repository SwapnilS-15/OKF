---
type: Paper Section
title: "D.2.3 Calculus (part 2 of 2)"
description: "Sparks of AGI, D Additional examples for mathematical reasoning › D.2 Further examples › D.2.3 Calculus (part 2 of 2), p. 136."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["D Additional examples for mathematical reasoning", "D.2 Further examples", "D.2.3 Calculus"]
pages: [136, 136]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=136"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, p. 136"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# D.2.3 Calculus (part 2 of 2)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › D Additional examples for mathematical reasoning › D.2 Further examples › D.2.3 Calculus · p. 136*

[p. 136]

Let P be a point on the hyperbola x+3xy+4x−5y = −9y−133. Find the shortest possible distance from the origin to P. There are different methods to approach this problem, but one possible way is to use calculus. We can try to minimize the distance function square d = x + y subject to the constraint x + 3xy + 4x − 5y = −9y − 133. To do this, we can use the method of Lagrange multipliers, which says that if d has a local extremum at a point (x, y) that satisfies the constraint, then there exists a constant λ such that the gradient of d is parallel to the gradient of the constraint, or equivalently, where g(x, y) = x + 3xy + 4x − 5y + 9y + 133 is the constraint function. The gradient of a function is a vector of its partial derivatives, so we have Equating the components of these vectors, we get the system of equations Moreover, we also have the constraint equation We can try to solve this system of three equations in three unknowns (x, y, λ) ... ChatGPT: We can write the equation of the hyperbola in standard form as To find the distance from the origin to a point on the hyperbola, we can use the distance formula: Substituting the coordinates of the point (x, y) into this formula, we get We want to minimize this distance subject to the constraint that the point lies on the hyperbola. This leads us to the following optimization problem: Minimize px2 + y2 subject to x+4x−9y  − 5y 3 = 1. 4 We can write this as a Lagrange optimization problem by introducing a Lagrange multiplier λ: Minimize px2 + y2 subject to x2+4x−9y2 − 5y 3 − λ( px2 + y2 − d) = 0. 4 Setting the partial derivatives of this expression with respect to x, y, and λ equal to 0, we get the system of equations x Both models realize that the method of Lagrange multipliers is useful in this question (this strategy is

relevant for questions involving minimizing a certain expression under a constraint). While ChatGPT applies

this method in an incorrect way (which, in case of a human, could be considered as a lack of comprehension),

GPT-4 produces a sound argument.

## Links

- Previous part: [D.2.3 Calculus (part 1)](/papers/sparks-of-agi/d-2-3-calculus-part-1.md)
- Next section: [D.2.4 Mathematical modeling](/papers/sparks-of-agi/d-2-4-mathematical-modeling-part-1.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

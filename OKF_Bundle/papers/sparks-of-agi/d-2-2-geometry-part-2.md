---
type: Paper Section
title: "D.2.2 Geometry (part 2 of 2)"
description: "Sparks of AGI, D Additional examples for mathematical reasoning › D.2 Further examples › D.2.2 Geometry (part 2 of 2), p. 133."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["D Additional examples for mathematical reasoning", "D.2 Further examples", "D.2.2 Geometry"]
pages: [133, 133]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=133"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, p. 133"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# D.2.2 Geometry (part 2 of 2)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › D Additional examples for mathematical reasoning › D.2 Further examples › D.2.2 Geometry · p. 133*

[p. 133]

Let A, B, C, D be four points on the plane. Suppose that the points A, B, C form the vertices of an equilateral triangle and that the distance between A and D is equal to the distance between B and D, which is equal to two thirds of the distance between A and B. How many different configurations which satisfy this are there up to rotation and dilation? The following question is rather simple, but one would typically need an illustration. GPT-4: There are two different configurations which satisfy this up to rotation and dilation. One way to see this is to use complex numbers to represent the points on the plane. Let A = 0, B = 1, and C = (1/2) + (√3)/2)i be the vertices of an equilateral triangle with unit side length. Then the point D must satisfy |D| = 2/3 and |D − 1| = 2/3, which implies that D is either (1/3) + (√3)/3)i or (1/3) − (√3)/3)i, depending on whether D lies inside or outside the triangle. These two choices correspond to the two configurations, and any other configuration can be obtained by rotating or dilating these two. ChatGPT: There are exactly two different configurations up to rotation and dilation which satisfy the given conditions. The first configuration is when point D is the midpoint of one of the sides of the equilateral triangle formed by A, B, and C. In this case, the distance between A and D, as well as the distance between B and D, will be equal to one-third of the distance between A and B. The second configuration is when point D is the centroid of the equilateral triangle. In this case, the distance between A and D, as well as the distance between B and D, will be equal to two-thirds of the distance between A and B. Therefore, there are exactly two different configurations which satisfy the given conditions. Here, both models give a correct final answer. However, scrutiny of ChatGPT’s argument reveals that it

is invalid, and points to a lack of comprehension the geometry underlying the problem.

## Links

- Previous part: [D.2.2 Geometry (part 1)](/papers/sparks-of-agi/d-2-2-geometry-part-1.md)
- Next section: [D.2.3 Calculus](/papers/sparks-of-agi/d-2-3-calculus-part-1.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

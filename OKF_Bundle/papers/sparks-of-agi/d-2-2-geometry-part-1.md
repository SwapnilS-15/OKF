---
type: Paper Section
title: "D.2.2 Geometry (part 1 of 2)"
description: "Sparks of AGI, D Additional examples for mathematical reasoning › D.2 Further examples › D.2.2 Geometry (part 1 of 2), pp. 130–133."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["D Additional examples for mathematical reasoning", "D.2 Further examples", "D.2.2 Geometry"]
pages: [130, 133]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=130"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 130–133"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# D.2.2 Geometry (part 1 of 2)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › D Additional examples for mathematical reasoning › D.2 Further examples › D.2.2 Geometry · pp. 130–133*

[p. 130]

It is reasonable to assume that geometric math questions would pose a more substantial challenge for language

models. Nonetheless, it is possible for GPT-4 to successfully address certain questions which would typically

necessitate a diagram or illustration, as shown next. Our first example requires basic knowledge in vector calculus.

[p. 131]

GPT-4 vs ChatGPT

Prompt:

GPT-4:

In a triangle ABC, D is on the edge AB, |DB| = 2|DA|. Suppose CA\~ = m, CD\~ = n, what is CB\~ ? There are a couple of ways to approach this problem, but one possible method is to use vector addition and subtraction. We can write: (1) and (2) Using the given information that |DB| = 2|DA|, we can also write: (3) Substituting (3) into (2), we get: (4) Substituting (4) into (1), we get: (5) Now, we can use the fact that CD\~ = n to write: CD\~ = CA\~ + AD\~ (6). Solving for AD\~ , we get: (7) Substituting (7) into (5), we get: (8) Simplifying, we get: (9) (10) This is the final answer. ChatGPT: Let’s call the length of segment AB x. Then the length of segment ADis x/3 and the length of segment DB is 2x/3. Since D is a point on line AB, we can write the following equation: n + m = x. Since the length of segment AD is x/3 and the length of segment DB is 2x/3, we can write the following equation: Solving the system of equations, we get: m = 2x/3 n = x/3 Therefore, the vector CB is equal to the negative of the vector CA, or −2x/3. GPT-4 obtains the correct solution, associating the geometric objects described in the question with the

vector notation and performing manipulations on these vectors. ChatGPT, near the beginning of the solution,

writes the equation n + m = x which compares vectors and scalars (which is incoherent). The following question relies on the application of basic geometric concepts such as the Pythagorean

theorem.

[p. 132]

GPT-4 vs ChatGPT

Prompt:

In a perfect square ABCD, |AB| = |BC| = |CD| = |DA|, E is the middle point of AD, F is the middle point of EB. Suppose |BF| = 6, what is the area of ABCD? GPT-4: There are a couple of ways to approach this problem, but one possible method is to use the Pythagorean theorem. We can observe that triangle ABE is a right triangle, with AE and AB as the legs and EB as the hypotenuse. Since E is the middle point of AD, we have |AE| = |ED| = |AB|/2. Since F is the middle point of EB, we have |BF| = |F E| = |EB|/2. We are given that |BF| = 6, so we can deduce that |EB| = 12. Using the Pythagorean theorem, we can find |AB| by solving: |AB| = 10.72 (approximate) Now that we have |AB|, we can find the area of ABCD by squaring it, since ABCD is a perfect square. Area of ABCD = |AB| Area of ABCD = 10.72 Area of ABCD = 114.92 **(approximate)** Therefore, the area of ABCD is about 114.92 square units. ChatGPT: Since E is the midpoint of AD, AE = ED. Similarly, since F is the midpoint of EB, EF = F B. Therefore, AE = ED = EF = F B. It follows that triangle AEF is an isosceles triangle with AF as the base and AE and EF as the equal legs. Since AF = 12 (the side length of the square), the area of triangle AEF is 36. Since triangle AEF is half of the area of square ABCD, the area of square ABCD is 2 × 36 = 72. Therefore, the area of ABCD is 72. In this example, one needs to first realize that the Pythogorean theorem is required and find the triangle

on which it needs to be applied, which GPT-4 does correctly (and later on correctly employs geometric con-

cepts such as the area of a perfect square and the midpoint of a line segment). Curiously, note that it takes

the square root of 115 and later takes the square of that number, using numerical estimates thus arriving

at a slightly innacurate number, rather than realizing that these estimates are unnecessary. Once again, the

output of ChatGPT is incoherent. The following question is quite simple, though unstructured, and relies on the understanding of the concept

of equivalence up to translations and rotations.

[p. 133]

GPT-4 vs ChatGPT

Prompt:

## Links

- Continues in: [D.2.2 Geometry (part 2)](/papers/sparks-of-agi/d-2-2-geometry-part-2.md)
- Parent section: [D.2 Further examples](/papers/sparks-of-agi/d-2-further-examples.md)
- Previous section: [D.2.1 Algebra](/papers/sparks-of-agi/d-2-1-algebra-part-2.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

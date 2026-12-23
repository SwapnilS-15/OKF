---
type: Paper Section
title: "D.2.1 Algebra (part 1 of 2)"
description: "Sparks of AGI, D Additional examples for mathematical reasoning › D.2 Further examples › D.2.1 Algebra (part 1 of 2), pp. 126–130."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["D Additional examples for mathematical reasoning", "D.2 Further examples", "D.2.1 Algebra"]
pages: [126, 130]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=126"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 126–130"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# D.2.1 Algebra (part 1 of 2)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › D Additional examples for mathematical reasoning › D.2 Further examples › D.2.1 Algebra · pp. 126–130*

[p. 126]

The following question is advanced high-school level in mathematics, and relies on knowledge of the concepts

of function composition and inversion.

[p. 127]

GPT-4 vs ChatGPT

Prompt:

GPT-4:

Suppose g(x) = f(x), g(0) = 5, g(4) = 7, g(3) = 2, g(7) = 9, g(9) = 6 what is f(f(f(6)))? Therefore, f(f(f(6))) = f(f(9)) = f(7) = 4. ChatGPT: We know that g(x) = f(x), so f(f(x)) = x. Therefore, we have The solution given by GPT-4 is correct and the argument is sound, while ChatGPT produces an incorrect

- There are different ways to approach this problem, but one possible method is to use the fact that g(x) = f(x)
- implies that f(g(x)) = x for any x in the domain of g. That is, applying f to both sides of the equation g(x) = f(x)
- gives f(g(x)) = f(f(x)) = x. This means that we can undo the effect of f by applying g, and vice versa.
- Using this idea, we can try to find f(6) by looking for the value of x such that g(x) = 6. From the given information,
- we see that g(9) = 6, so f(6) = f(g(9)) = 9. Similarly, we can find f(9) by looking for the value of x such that g(x) = 9.
- We see that g(7) = 9, so f(9) = f(g(7)) = 7. Finally, we can find f(7) by looking for the value of x such that g(x) = 7.
- We see that g(4) = 7, so f(7) = f(g(4)) = 4.

solution which (in the case of a human) would reflect a lack of understanding of the concept of function

inversion. In the next example, both models produce a wrong answer. The argument produced by GPT-4 actually

has the correct answer hidden in it, but it still gives a wrong bottom line (perhaps because it begins by stating

a wrong answer). The argument produced by ChatGPT is mostly incoherent.

[p. 128]

GPT-4 vs ChatGPT

Prompt:

Take a number x, and then apply an iterative procedure where each iteration multiplies the previous number by 2 and then subtract 1 from it. What is the condition on the starting number, x so that at some point we reach a number higher than 1000? GPT-4: There is no condition on the starting number x that is necessary in order to eventually reach a number higher than 1000. No matter what number we start with, repeated application of the procedure (multiply by 2, subtract 1) will eventually yield a number greater than 1000. To see why, note that each time we apply the procedure, the number either stays the same (if we started with x = 1) or it increases. Specifically, if we start with a number x > 1, then after applying the procedure we will have: So the number increases with each iteration. As a result, no matter what number we start with, we will eventually surpass any finite target (such as 1000). ChatGPT: At each iteration, the number x is multiplied by 2 and then subtracted by 1. Hence, after n iterations, the result is: The number xn will be greater than 1000 if 2(x) − (2 − 1) > 1000, which can be rearranged to: 2(x) > 2 So, the condition for the starting number x to reach a number greater than 1000 after n iterations is that x > 2. For n = 10, we have 2 = 512, so x > 512 is a sufficient condition for xn > 1000. The next question is fairly simple. In order to solve it, one needs to simplify an equation in a straight-

forward way, after which one is only left with an equation involving terms x , X and x, at which point one

can realize that this is a quadratic equation in x which can be solved by substitution.

[p. 129]

GPT-4 vs ChatGPT

Prompt:

GPT-4:

Find the real roots to x − 2x − 7 = (x + 1) − x − 2x. Simplify the equation by moving everything to one side: Expanding and combining like terms, we get: To find the real roots, we can try to factor this polynomial. One way to do this is to make a substitution, such as u = x. Then the equation becomes: u − 2u − 8 = 0. This is a quadratic equation in u, which we can factor as: (u − 4)(u + 2) = 0. Then we can solve for u by setting each factor to zero: Now we can substitute back x for u and solve for x: However, the second equation has no real solutions, since we cannot take an even root of a negative number. Therefore, the only real roots are: ChatGPT: We can rewrite the given equation as so Then so We can factor the right side as (x − 1)(x + 7), so If x − 1 = 0, then x = 1. Otherwise, x + 7 = 0, so x = ±i √47. Thus, the roots are x = 1, ±i √47. GPT-4 gives a correct solution while ChatGPT begins by rearranging the terms without any clear direc-

tion or purpose, and ends up with an incorrect solution. Our final example involves high-school level trigonometry question that has been translated from the 2022

Chinese College Entrance Exam problems.

[p. 130]

GPT-4 vs ChatGPT

Prompt:

GPT-4:

## Links

- Continues in: [D.2.1 Algebra (part 2)](/papers/sparks-of-agi/d-2-1-algebra-part-2.md)
- Parent section: [D.2 Further examples](/papers/sparks-of-agi/d-2-further-examples.md)
- Previous section: [D.2 Further examples](/papers/sparks-of-agi/d-2-further-examples.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

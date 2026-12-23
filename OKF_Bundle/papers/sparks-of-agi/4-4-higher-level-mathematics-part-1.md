---
type: Paper Section
title: "4.4 Higher-level mathematics (part 1 of 3)"
description: "Sparks of AGI, 4 Mathematical abilities › 4.4 Higher-level mathematics (part 1 of 3), pp. 39–41."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["4 Mathematical abilities", "4.4 Higher-level mathematics"]
pages: [39, 41]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=39"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 39–41"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.4 Higher-level mathematics (part 1 of 3)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 4 Mathematical abilities › 4.4 Higher-level mathematics · pp. 39–41*

[p. 39]

We conclude this section with a few examples that demonstrate the model’s potential performance on more advanced mathematical topics. These examples have been intentionally selected to demonstrate the model’s capabilities, and it is important to note that the model does not always succeed with questions of this level of difficulty. Instead, they are meant to showcase the extent of the model’s capabilities, suggesting what future models might be able to achieve.

[p. 40]

We begin with a simplification of a question which appeared in the 2022 International Mathematics Olympiad (IMO).

GPT-4

Prompt:

Suppose g is a continuous smooth function such that for every x > 0, there is **one and only one** y > 0 such that g(x) + g(y) ≤ 2xy. Can you prove that g(x) = x?

GPT-4:

There are a few possible ways to approach this problem, but one possible method is as follows: - Assume, for the sake of contradiction, that g(x) is not equal to x for some x > 0. - Then, either g(x) < x or g(x) > x for that x. - If g(x) < x, then let y = x. Then g(x) + g(y) = 2g(x) < 2x = 2xy. - If g(x) + g(y) < 2xy, then g(x) + g(y) is strictly less than the upper bound of 2xy for positive x and y. - This means that there is some room to increase y slightly and still satisfy the inequality g(x) + g(y) ≤ 2xy. - For example, let y = y + , where is a small positive number such that g(x) + g(y) < 2xy. This is possible because g is continuous and smooth, so it does not have any jumps or kinks that would prevent such a choice of epsilon. - Then, y is another positive number such that g(x) + g(y ) ≤ 2xy, which contradicts the assumption that y is the one and only one positive number that satisfies this condition given x. - Therefore, if g(x) < x, then g(x) + g(y) cannot be strictly less than 2xy, and it must be equal to 2xy. - If g(x) > x, then let y be the unique positive solution of g(x) + g(y) = 2xy. Then g(y) < (y), since otherwise we would have g(x) + g(y) > 2xy, which contradicts the existence of y given x.

- But then, by the same argument as before, we can let x = y = y and obtain a contradiction, since g(y) + g(y) =

2g(y) < 2y = 2yy, which contradicts the uniqueness of y given y. - Therefore, g(x) must be equal to x for all x > 0, as required.

What distinguishes this question from those that typically appear in undergraduate calculus exams in STEM subjects is that it does not conform to a structured template. Solving it requires a more creative approach, as there is no clear strategy for beginning the proof. For example, the decision to split the argument into two cases (g(x) > x and g(x) < x) is not an obvious one, nor is the choice of y (its reason only becomes clear later on in the argument). Furthermore, the solution demands knowledge of calculus at the undergraduate level. Nevertheless, GPT-4 manages to produce a correct proof.

The second example is in the form of a discussion which concerns algorithms and graph theory, topics typically covered in the first or second year of an undergraduate computer science degree. The discussion is comparable to that of a graduate-level interview.

[p. 41]

GPT-4

Human: Can you remind me what a k-SAT problem is?

AI: A k-SAT problem is a type of logical problem that involves finding a way to assign truth values (true or false) to a set of variables that appear in a collection of clauses, each of which consists of a disjunction (logical OR) of exactly k literals. A literal is either a variable or its negation. For example, (x1 OR NOT x2 OR x3) is a clause with k = 3 and three literals.

The problem is to find an assignment of truth values to the variables that satisfies (makes true) all the clauses in the collection, or to determine that no such assignment exists. This is called the satis fiability problem, or SAT for short.

Human: What’s the most obvious way (the first thing you would refer to when teaching a class) to solve a k-SAT problem?

AI: There are different ways to approach the k-SAT problem, but one of the most obvious and straightfor ward methods is to use brute force, or exhaustive search. This means trying all possible combinations of truth values for the variables, and checking if any of them satisfies all the clauses. For example, if there are n variables, there are 2 possible combinations to try.

Human: Ok, great. Now, given the instance of a k-SAT problem suppose that I define a graph where each vertex refers to a variable in the instance, and two vertices are connected by an edge if and only if the two variables appear in the same clause. Suppose that for a certain instance, the graph I just described has two connected components of size n/2 each. In this case, is there a more efficient way to solve the k-SAT instance?

## Links

- Topic: [Mathematical reasoning](/topics/mathematical-reasoning.md)
- Continues in: [4.4 Higher-level mathematics (part 2)](/papers/sparks-of-agi/4-4-higher-level-mathematics-part-2.md)
- Parent section: [4 Mathematical abilities](/papers/sparks-of-agi/4-mathematical-abilities.md)
- Previous section: [4.3 Mathematical modeling in various domains](/papers/sparks-of-agi/4-3-mathematical-modeling-in-various-domains-part-3.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

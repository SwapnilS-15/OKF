---
type: Paper Section
title: "4.4 Higher-level mathematics (part 2 of 3)"
description: "Sparks of AGI, 4 Mathematical abilities › 4.4 Higher-level mathematics (part 2 of 3), pp. 41–42."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["4 Mathematical abilities", "4.4 Higher-level mathematics"]
pages: [41, 42]
part: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=41"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 41–42"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.4 Higher-level mathematics (part 2 of 3)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 4 Mathematical abilities › 4.4 Higher-level mathematics · pp. 41–42*

[p. 41]

AI: Yes, there is a more efficient way to solve the k-SAT instance in this case. Since the graph has two connected components, this means that the clauses can be partitioned into two subsets, such that each subset only involves the variables in one component. Therefore, the k-SAT instance is equivalent to solving two independent k-SAT instances, each with n/2 variables. This reduces the number of possible combinations to try from 2 to 2n/2 + 2n/2, which is much smaller for large n. In general, the more dis connected the graph is, the easier the k-SAT instance becomes, because it can be decomposed into smaller subproblems.

Human: Now suppose that the graph has only one connected component, but if you were to remove one single edge, then it would have two connected components. Can you suggest an algorithm in this case? AI: One possible algorithm in this case is to use a divide and conquer strategy. First, identify the edge that, if removed, would split the graph into two components. Then, assign a truth value to one of the variables that are connected by that edge, and solve the resulting k-SAT instance recursively. If the instance is satisfiable, then return the solution. If the instance is unsatisfiable, then assign the opposite truth value to the same variable, and solve the k-SAT instance recursively again. If the instance is still unsatisfiable, then return that the original k-SAT instance is unsatisfiable. This algorithm reduces the number of possible combinations to try from 2 to 2 + 2, which is still better than brute force. However, this algorithm depends on finding the edge that splits the graph, which may not be easy in general.

Human: Can you generalize this principle to the case that the graph has q edges which, if removed, would split the graph into p connected components?

AI: The general principle is similar, but more complicated. The idea is to assign truth values to the variables that are connected by the q edges that split the graph, and solve the resulting k-SAT instance recursively for each possible assignment. If any of the assignments leads to a satisfiable k-SAT in stance, then return the solution. If none of the assignments leads to a satisfiable k-SAT instance, then return that the original k-SAT instance is unsatisfiable. This algorithm reduces the number of possible combinations to try from 2 to 2 × 2(n−q)/p, which is better than brute force if q is small and p is large. However, this algorithm also depends on finding the q edges that split the graph, which may be hard in general.

Human: Note that the complexity that you wrote is only correct in the case that all connected components are of the same size. Can you find a more general formula?

AI: Yes, you are right. The more general formula is 2 × Pi 2ni , where ni is the number of variables in the i-th connected component, and the sum is over all p components. This is because each component has 2 possible combinations to try, and the q edges that split the graph have 2 possible assignments. This formula is equal to the previous one if all ni are equal to (n − q)/p.

Figure 4.6: A discussion regarding k-SAT problems and graph theory.

GPT-4 demonstrates understanding of the concepts from graph theory and algorithms. It is able to reason about an abstract graph construction, which relates to a constraint satisfaction problem, and deduce correct conclusions about the SAT problem (to the best of our knowledge, this construction does not appear in the mathematical literature). The conversation reflects profound understanding of the undergraduate-level mathematical concepts discussed, as well as a significant extent of creativity. Although GPT-4 makes a mistake in one instance (writing 2 rather than 2n/2), the subsequent conversation demonstrates that this error does not reflect a lack of understanding. Rather, GPT-4 seems to have made an error in a manner

[p. 42]

similar to a human typo, as it later provides the correct generalization of the formula.

Our last example requires the grasp of a new mathematical definition, and combines knowledge in both number theory and probability. The model produces a sound argument but makes a counting mistake at the end which leads to an incorrect final answer.

GPT-4

Prompt:

A good number is a 5-digit number where the 1,3,5-th digits are odd numbers and they form an increasing arithmetic progression, and the number is divisible by 3. If I randomly sample a good number, what is the probability that its 2nd digit is 4?

GPT-4:

There are a few ways to approach this problem, but one possible method is to use some modular arithmetic and enumeration. First, we can observe that a 5-digit number is divisible by 3 if and only if the sum of its digits is divisible by 3. So, if we let the 5-digit number be abcde, where a, c, and e are odd digits forming an arithmetic progression, we have the equation:

## Links

- Previous part: [4.4 Higher-level mathematics (part 1)](/papers/sparks-of-agi/4-4-higher-level-mathematics-part-1.md)
- Continues in: [4.4 Higher-level mathematics (part 3)](/papers/sparks-of-agi/4-4-higher-level-mathematics-part-3.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

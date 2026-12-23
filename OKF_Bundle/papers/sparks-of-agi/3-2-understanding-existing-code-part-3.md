---
type: Paper Section
title: "3.2 Understanding existing code (part 3 of 3)"
description: "Sparks of AGI, 3 Coding › 3.2 Understanding existing code (part 3 of 3), pp. 28–29."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["3 Coding", "3.2 Understanding existing code"]
pages: [28, 29]
part: [3, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=28"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 28–29"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.2 Understanding existing code (part 3 of 3)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 3 Coding › 3.2 Understanding existing code · pp. 28–29*

[p. 28]

Finally, the function assigns the maximum value of arr to the key tostr(3, 4) in the dictionary and returns that value.It is not clear from the code what the expected output of the function is, as the specific problem that the function is solving is not provided. Additionally, the function uses nested for loops and recursion that can be computationally expensive and may cause the function to run into an infinite loop if the base case is not well defined.

Figure 3.7: GPT-4 executes Python code.

Executing pseudo-code. Compiling and executing code written in programming languages is easy, but that also demands strict adherence to syntax and semantics. Compilers cannot handle vague or informal expressions, or natural language descriptions of functionality. In contrast, we ask GPT-4 to execute non-trivial pseudocode in Figure 3.8, noting that it is able to execute and explain every step (including recursion). ChatGPT is not able to execute, even though it seems able to interpret each line of the code.

In the example below, GPT-4 correctly interprets the informal description of the merge array function, which merges two arrays into one array with missing elements. It also understands the recursive function rec

[p. 29]

that is defined in a sketchy way. Remarkably, GPT-4 executes the code directly, without translating it into other well-defined programming languages. This demonstrates the potential of AGI models as a novel tool for programming with natural language, which could revolutionize the way we code in the future.

GPT-4

Prompt:

I have a python function merge\_array, the function takes two arrays of length m, n respectively, and output a new array by merging the first m-1 element of the first array and the last n - 1 elements of the second array. Suppose I call the merge\_array function in the following way: function rec input: one array A, integer k code: if the length of A is less than k, we first call rec(A + [length(A)], k) to get B after that, call merge\_array(B, B) to get C return C. if the length of A is larger or equal to k, return A. end rec Can you tell me what is the execution of rec([5, 10, 88], 6) with intermediate steps?

GPT-4:

One possible execution of rec([5, 10, 88], 6) with intermediate steps is:

\- Since the length of A is 3, which is less than k = 6, we first call rec(A + [length(A)], k) to get B. That is, we call rec([5, 10, 88, 3], 6). - In the recursive call, the length of A is 4, which is still less than k = 6, so we again call rec(A + [length(A)], k) to get B. That is, we call rec([5, 10, 88, 3, 4], 6). - In the second recursive call, the length of A is 5, which is still less than k = 6, so we again call rec(A + [length(A)], k) to get B. That is, we call rec([5, 10, 88, 3, 4, 5], 6). - In the third recursive call, the length of A is 6, which is equal to k = 6, so we return A as B. That is, we return [5, 10, 88, 3, 4, 5] as B. - In the second recursive call, we have B = [5, 10, 88, 3, 4, 5], so we call merge\_array(B, B) to get C. The merge\_array function takes the first m - 1 = 5 elements of the first array and the last n - 1 = 5 elements of the second array and merges them into a new array. That is, C = [5, 10, 88, 3, 4, 10, 88, 3, 4, 5]. We return C as B. - In the first recursive call, we have B = [5, 10, 88, 3, 4, 10, 88, 3, 4, 5], so we call merge\_array(B, B) to get C. The merge\_array function takes the first m - 1 = 9 elements of the first array and the last n - 1 = 9 elements of the second array and merges them into a new array. That is, C = [5, 10, 88, 3, 4, 10, 88, 3, 4, 10, 88, 3, 4, 10, 88, 3, 4, 5]. We return C as B. - In the original call, we have B = [5, 10, 88, 3, 4, 10, 88, 3, 4, 10, 88, 3, 4, 10, 88, 3, 4, 5], so we return B as the final output of rec([5, 10, 88], 6).

Figure 3.8: GPT-4 executes pseudo-code.

To obtain another preliminary evaluation on how well GPT-4 can maintain the states of the code, in the Appendix C.7, we run the iconic pseudo code for large numbers multiplication in a zero shot manner on GPT-4 with hundreds of randomly sampled inputs of multiple lengths. The code demands GPT-4 to update and remember the state of the array for a large number of steps. We observe that GPT-4, despite being trained as a (non-exact) natural language model, can nearly correctly preserve the states of the code with more than 50 updates.

## Links

- Previous part: [3.2 Understanding existing code (part 2)](/papers/sparks-of-agi/3-2-understanding-existing-code-part-2.md)
- Next section: [4 Mathematical abilities](/papers/sparks-of-agi/4-mathematical-abilities.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

---
type: Paper Section
title: "C.7 Testing GPT-4’s ability to execute (pseudo) code"
description: "Sparks of AGI, C Appendix for the Coding section › C.7 Testing GPT-4’s ability to execute (pseudo) code, p. 121."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["C Appendix for the Coding section", "C.7 Testing GPT-4’s ability to execute (pseudo) code"]
pages: [121, 121]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=121"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, p. 121"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# C.7 Testing GPT-4’s ability to execute (pseudo) code

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › C Appendix for the Coding section › C.7 Testing GPT-4’s ability to execute (pseudo) code · p. 121*

[p. 121]

We ask GPT-4 to execute the following pseudo code: GPT-4 Prompt: function f: input num1, num2, p. assign val <- num1 \* num2 + p assign ret1 <- val % 10 assign ret2 <- val // 10 we return ret1, ret2 end function. function g: input: array1, array2. m is the length of array1. n is the length of array2. p <- 0 r is a all zero array of length m + n+ 1 loop i from 0 to n - 1. loop j from 0 to m - 1. assign p <- r[i + j] call f with input array1[i], array2[j] and p we get ret1, ret2 as the return value. update r[j + i] <- ret1 add r[j + i + 1] by ret2. end loop end loop finally, we return r. end g What is the output of g on [...], [...]? Compute it with intermediate steps. Figure C.4: Measuring GPT-4’s pseudo code execution ability. The g takes two input arrays, the output is obtained by reversing and concatenating the digits of two arrays

and then multiplying them. We fix one input array to a length 4 array, with each element randomly sampled

from 1−9, and vary the length of the other array. We obtain the following accuracy versus length/steps (step

here means how many time the array r will be updated.) We can see that even with 96 steps (when the output of the model approaches its token limit of 8129 ), the

Length/Steps       4/32 6/48 8/64 10/80 12/96
Accuracy (100 samples)  95%   88%   78%   62%    54%

model still manages to keep track of the array r up to 54% (here, the accuracy means that the percentage

of the input instances where the output is an exact match). Obviously, this is not acceptable as a compiler

(executor) yet, but already a significant step towards an AGI compiler capable of executing pseudo code. Indeed, GPT-4 can also apply its skills to pseudo-code by generating equivalent code in a specific pro-

gramming language. This task is not challenging for GPT-4, as it has already shown its remarkable coding

abilities follow from natural language instructions. In this section, our main point is to demonstrate that

GPT-4 can not only write code, but also understand how programming works and execute it correctly.

## Links

- Previous section: [C.5 Example for graphical user interface programming](/papers/sparks-of-agi/c-5-example-for-graphical-user-interface-programming-part-3.md)
- Next section: [D.1 Limitations](/papers/sparks-of-agi/d-1-limitations-part-1.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

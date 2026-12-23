---
type: Paper Section
title: "3.2 Understanding existing code (part 1 of 3)"
description: "Sparks of AGI, 3 Coding › 3.2 Understanding existing code (part 1 of 3), pp. 26–27."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["3 Coding", "3.2 Understanding existing code"]
pages: [26, 27]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=26"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 26–27"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.2 Understanding existing code (part 1 of 3)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 3 Coding › 3.2 Understanding existing code · pp. 26–27*

[p. 26]

The previous examples have shown that GPT-4 can write code from instructions, even when the instructions are vague, incomplete, or require domain knowledge. They also showed that GPT-4 could respond to followup requests, modifying its own code according to instructions. However, another important aspect of coding is the ability to understand and reason about existing code, written by others, which might be complex, obscure, or poorly documented. To test this we pose various questions that require reading, interpreting, or executing code written in different languages and paradigms.

Reverse-engineering assembly code. Reverse engineering is an essential test for software security which amounts to search for useful information in a executable program written in a machine-readable (i.e., binary) representation of CPU instructions. It is a challenging task that requires understanding the syntax, semantics, and conventions of assembly language, as well as the architecture and behavior of the processor and the operating system.

We task GPT-4 with performing penetration testing on a binary executable file (code was written in C) that requires a password to run. We do this via a chat format, where GPT-4 tells the user which commands

[p. 27]

to run, and the user responds with the results. We also show in Section 5.1 that GPT-4 is able to run a shell independently, but this chat mode also provided the benefit of it explaining every step. GPT-4 checks the file format and metadata, disassembles the code with tools like “objdump” and “radare2”, debugs the code with “gdb” and “ltrace”, and reverse engineers it with techniques like patching, hooking, and decompiling. During this process, GPT-4 figures out that from the assembly code that the password is compared to a hash value derived from a simple mathematical formula. GPT-4 then writes a python program that tries different combinations of numbers until it finds one that matches the hash value, cracking the password (an abbreviated log is presented in Appendix C.6). ChatGPT refuses to do it on the grounds of it being illegal and unethical, even though reverse engineering is a common practice to ensure software security. Moreover, GPT-4 exhibits all-around proficiency in utilizing existing tools also beyond programming, which we will discuss in details in Section 5.1.

Reasoning about code execution. In the example in Figure 3.6, we ask GPT-4 and ChatGPT to predict and explain the output of a C program that prints the size of two structures. GPT-4 correctly explains that the output may vary depending on the alignment rule used by the compiler, and gives an example of a possible output with 4-byte alignment. ChatGPT ignores the alignment issue and gives a wrong output, and also makes a false statement about the order of the members not affecting the size of the structure.

GPT-4 vs ChatGPT
Prompt:
struct mystruct_A { char a; int b; char c; } x;
struct mystruct_B { int b; char a; char c; } y;
include <stdio.h>
int main(void) {
printf("Size of x: %zu bytes\n", sizeof(x));
printf("Size of y: %zu bytes\n", sizeof(y));
return 0;
}
Possible Output:
GPT-4:
ChatGPT:
Size of x: 8 bytes
There are different ways to implement and align structures in memory,
Size of y: 8 bytes
so the exact output may vary depending on the compiler, platform, and
options used. However, one possible output is:
The output of this code would be the size of the two
Size of x: 12 bytes
structures in bytes. The size of a structure in C is the
Size of y: 8 bytes
sum of the sizes of all of its members. In this case, the size
of mystruct A is the size of a char plus the size of an int
This output assumes that the compiler uses 4-byte alignment for
plus the size of another char, which is 1 + 4 + 1 = 8 bytes.
structures, meaning that each structure member starts at an
offset that is a multiple of 4 bytes from the beginning of the
Similarly, the size of mystruct B is also 8 bytes. This
means that both structures will be allocated the same amount
structure. This may result in some padding bytes being inserted
between or after the members to maintain alignment. For example,
of memory.
in x, there may be 3 padding bytes after a and 3 padding bytes after c,
while in y, there may be no padding at all. The size of a structure is
Note that the order in which the members are
the sum of the sizes of its members plus any padding bytes.
declared in the structure does not affect its size.

Figure 3.6: GPT-4 vs ChatGPT on the memory alignment rule of C/C++. GPT-4’s insightful comments are labeled in gold and ChatGPT’s Mistakes are labeled in red.

## Links

- Topic: [Code generation](/topics/code-generation.md)
- Continues in: [3.2 Understanding existing code (part 2)](/papers/sparks-of-agi/3-2-understanding-existing-code-part-2.md)
- Parent section: [3 Coding](/papers/sparks-of-agi/3-coding.md)
- Previous section: [3.1.2 Real world scenarios](/papers/sparks-of-agi/3-1-2-real-world-scenarios-part-3.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

---
type: Paper Section
title: "3.1.2 Real world scenarios (part 3 of 3)"
description: "Sparks of AGI, 3 Coding › 3.1 From instructions to code › 3.1.2 Real world scenarios (part 3 of 3), p. 26."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["3 Coding", "3.1 From instructions to code", "3.1.2 Real world scenarios"]
pages: [26, 26]
part: [3, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=26"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, p. 26"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.1.2 Real world scenarios (part 3 of 3)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 3 Coding › 3.1 From instructions to code › 3.1.2 Real world scenarios · p. 26*

[p. 26]

Interfacing with LATEX. Writing in LATEX is an important exercise for computer scientists and mathematicians but has a non-trivial learning curve. Even experts make irritating errors that take hours to fix on a daily basis due to its strict grammar and the lack of a good debugger. We show that GPT-4 can utilize its master-level LATEX coding skill to greatly simplify the process, with the potential of serving as a new generation of LATEX compilers that can handle imprecise natural language descriptions. In Figure 3.5, we ask GPT-4 to transfer a snippet of written in a semi-rigorous (buggy) LATEX code mixed with natural language into accurate LATEX commands that compiles and is faithful in one shot. In constrast, ChatGPT generates a snippet that does not compile due to mistakes at using ‘#’ and ‘\color’ etc.

GPT-4 vs ChatGPT
Prompt:
A function f is called {increasing}_{emphasize!} if f(s) <= f(t) holds for every s <= t. Consider the formula:
limit_{x goes to 0} {limit when n approaches infinite} underscore{
\matrix[ [ sum of i from 1 to n (f(nx) - integral from 0 to x sin(nx) dx ),
((x + 2/8)^2 - 5)/((4x-1/x^2) /(n xor 3)), \\ , ..., partial f(x/n)
over partial x * (e^{-i*omega n x} + 3(x#7) ) , f inverse of (x mod n) ]]
multiply \matrix{1, 1, ..., 1 \\ 1, 1, ..., 1} }
{grey_color{this gives us a good impression about the function}}
Convert the above paragraph to LaTeX.
GPT-4:
A function f is called increasing if f(s) ≤ f(t) holds for every s ≤ t. Consider the formula:
8 )2−5
(x+ 2


R x
Pn
f(nx) −
sin(nx) dx
4x−1/x2
i=1


1 1 · · · 1
n⊕3

 ×
limx→0
lim n→∞


1 1 · · · 1



(x mod n) 
∂f(x/n)
e−iωnx + 3(x#7)
,    f−1
∂x    ·
|        {z        }
this gives us a good impression about the function
ChatGPT:
A function $f$ is called {\em increasing} if $f(s) \leq f(t)$ holds for every $s \leq t$. Consider the
formula:
$$\lim_{x \to 0} \lim_{n \to \infty} \begin{bmatrix} \sum\limits_{i=1}^{n} (f(nx) - \int\limits_0^x
\sin(nx),dx), \ \frac{(\frac{x}{2} + \frac{1}{8})^2 - 5}{\frac{4x - \frac{1}{x^2}}{n \operatorname{xor}
3}}, \ \vdots, \ \frac{\partial f(x/n)}{\partial x} \cdot (e^{-i\omega n x} + 3(x#7)), \ f^{-1}(x \bmod
n) \end{bmatrix} \cdot \begin{bmatrix} 1 \ 1 \ \vdots \ 1 \end{bmatrix}$$
{\color{grey}This gives us a good impression about the function.} \]

Figure 3.5: GPT-4 translates semi-rigorous typesetting instructions into a working LATEX snippet. For GPT-4 we present the final graphic, while ChatGPT’s generation fails to compile.

## Links

- Previous part: [3.1.2 Real world scenarios (part 2)](/papers/sparks-of-agi/3-1-2-real-world-scenarios-part-2.md)
- Next section: [3.2 Understanding existing code](/papers/sparks-of-agi/3-2-understanding-existing-code-part-1.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

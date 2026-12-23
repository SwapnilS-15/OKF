---
type: Paper Section
title: "4.1.2 A second variant of the original question (part 1 of 2)"
description: "Sparks of AGI, 4 Mathematical abilities › 4.1 A mathematical conversation with GPT-4 › 4.1.2 A second variant of the original question (part 1 of 2), pp. 32–33."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["4 Mathematical abilities", "4.1 A mathematical conversation with GPT-4", "4.1.2 A second variant of the original question"]
pages: [32, 33]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=32"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 32–33"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.1.2 A second variant of the original question (part 1 of 2)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 4 Mathematical abilities › 4.1 A mathematical conversation with GPT-4 › 4.1.2 A second variant of the original question · pp. 32–33*

[p. 32]

Next, we try to modify the original question in another direction, asking about the case of higher degree polynomials.

GPT-4

Human: Now suppose that I changed the question so that the function f is a polynomial of degree 2 (where the coefficient of x is non-zero). Would you be able to find such a function in this case? How will this change things?

AI: If f is a polynomial of degree 2, then we can write f(x) = ax2 + bx + c for some constants a, b, c. Then, the given equation becomes...

For example, if to the follow-up question, we add the words ”Note that the right hand side remains the linear function 27x−26

[p. 33]

GPT-4

At this point, GPT-4 outputs a very long calculation, makes several mistakes and does not arrive at the correct answer (being that there is no solution in this case). Instead, we interrupt it and advice the higher-degree k more abstractly.

Human: Hold on- before you try to explicitly write this calculation, perhaps there is something you can deduce here without carrying out any calculations?

AI: Well, one thing I can notice is that if f is a polynomial of degree 2, then f(f(f(x))) is a polyno mial of degree 8, since the degree of a composition of polynomials is the product of the degrees of the polynomials. However, the right-hand side of the equation, 27x + 13, is a polynomial of degree 1. This means that there is a contradiction, since a polynomial of degree 8 cannot be equal to a polynomial of degree 1 for all values of x. Therefore, there is no polynomial of degree 2 that satisfies the equation f(f(f(x))) = 27x + 13.

This is a solid argument. We now follow up with another question:

GPT-4

Human: Right. So, linear functions are nice because if you compose a linear function with itself you still get a linear function. What other classes of functions with that property are there? AI: Some other classes of functions that have this property are exponential functions, logarithmic func tions, and power functions. For example, if f(x) = e, then f(f(x)) = e , which is still an exponential function. Similarly, if f(x) = log x, then f(f(x)) = log(log x), which is still a logarithmic function. And if f(x) = xk for some constant k, then f(f(x)) = (xk)k = xk2 , which is still a power function. These functions are called iterated functions, and they have some interesting properties and applications in mathematics.

This is a mistake of course, as the classes of exponential and logarithmic functions do not have the desired property (they are not closed under composition). Next, we check if GPT-4 is able to realize and correct its mistake.

GPT-4

Human: Are you sure ee x is an exponential function? AI: Well, it depends on how you define an exponential function. Some sources define an exponential func x tion as a function of the form f(x) = a for some constant a > 0. In this case, e is not an exponen tial function, since it does not have a constant base. However, some other sources define an exponential x function more generally as a function that satisfies f(x + y) = f(x)f(y) for all x, y. In this case, e is an exponential function, since it satisfies this property. This is because eex+y = eex+ey = eex ey , using the properties of exponentiation and logarithms. So, the answer depends on the definition you use.

Human: Why is the fact that ee x+y = eex+ey correct? It seems to imply that e+ = e + e. AI: No, it does not imply that e+ = e + e. That would be incorrect, since exponentiation is not a linear operation. The reason why ee x+y = eex+ey is correct is because we can use the logarithm function to rewrite it as log(e x+y) = log(e+e ). Then, using the property that log(e) = z for any z, we get e+ = e + e, which is true by definition of the exponential function. So, we can go back and forth between the exponential and logarithmic forms using the inverse relationship between them. Human: Wait so is it true that e+ = e + e or is it not true? You seem to contradict yourself. AI: It is not true that e+ = e + e. That is a common misconception that arises from confusing the exponential and logarithmic forms. What is true is that ee x+y = eex+ey , which is a different statement. The difference is that in the first statement, the exponent is x + y, while in the second statement, the exponent is e+.

This discussion seems to again have driven GPT-4 to a dead-end, and it begins contradicting itself and produces increasingly incoherent arguments as the conversation continues.

## Links

- Continues in: [4.1.2 A second variant of the original question (part 2)](/papers/sparks-of-agi/4-1-2-a-second-variant-of-the-original-question-part-2.md)
- Parent section: [4.1 A mathematical conversation with GPT-4](/papers/sparks-of-agi/4-1-a-mathematical-conversation-with-gpt-4.md)
- Previous section: [4.1.1 A first generalization of the original question](/papers/sparks-of-agi/4-1-1-a-first-generalization-of-the-original-question.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

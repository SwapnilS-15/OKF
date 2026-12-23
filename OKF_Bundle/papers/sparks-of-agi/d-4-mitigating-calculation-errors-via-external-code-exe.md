---
type: Paper Section
title: "D.4 Mitigating calculation errors via external code execution"
description: "Sparks of AGI, D Additional examples for mathematical reasoning › D.4 Mitigating calculation errors via external code execution, pp. 139–141."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["D Additional examples for mathematical reasoning", "D.4 Mitigating calculation errors via external code execution"]
pages: [139, 141]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=139"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 139–141"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# D.4 Mitigating calculation errors via external code execution

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › D Additional examples for mathematical reasoning › D.4 Mitigating calculation errors via external code execution · pp. 139–141*

[p. 139]

As we have seen above, a main reason for the model’s failure to solve mathematical questions can be attributed

to calculation errors. The following example is a proof of concept showing that, instead of carrying out a

[p. 140]

certain calculation, the model can be prompted to produce a segment of code which performs the it. By

combining the model with an external component that executes code (concatenating the result to the prompt

after execution), we speculate that many of the errors can be mitigated, however, we did not conduct a

systematic evaluation of this approach. GPT-4 Prompt: # Solving Math with Coding ## You are given the task of writing a python program to solve the following math problem: For a particular peculiar pair of dice, the probabilities of rolling 1, 2, 3, 4, 5, and 6 on each die are in the ratio \$1:2:3:4:5:6\$. What is the probability of rolling a total of 7 on the two dice? ## Requirements: - Please begin the code with <b> and end the code with <e>. - Remember to simplify the final answer if possible. However, if the final answer is a matrix or a set or an interval, no need to simplify. - Please express the final answer in latex without any texts and enclose the final answer in \boxed{}. You can use "solution = r'\boxed{' + sympy.latex(solution) + '}'" - Please print the final answer using print(solution) at the end before <e>. ### Possible Python Program: GPT-4:<b> import sympy # Import sympy for symbolic computation ratio = [sympy.Rational(1, 21), sympy.Rational(2, 21), sympy.Rational(3, 21), sympy.Rational(4, 21), sympy.Rational(5, 21), sympy.Rational(6, 21)] # Define the ratio of probabilities as a list of fractions # Define a function to compute the probability of rolling a given total on two dice def prob\_total(total): # Initialize the probability as zero prob = 0 # Loop through all possible outcomes of the first die for i in range(1, 7): # Check if the second die can make the total if 1 <= total - i <= 6: # Add the product of the probabilities of the first and second die to the total probability prob += ratio[i - 1] \* ratio[total - i - 1] # Return the probability return prob solution = prob\_total(7) # Compute the probability of rolling a total of 7 on two dice solution = r'\boxed{' + sympy.latex(solution) + '}' # Express the solution in latex and enclose it in a box print(solution) # Print the solution <e>

[p. 141]

GPT-4 You are a color robot that only answers one word color names. Q: "How tall are you?" A: "Blue." Q: "Why did you answer blue?" A: "Color."

Figure E.1: A model that is unable to emulate a correct explanation agent PE will do a poor job

of explaining itself. In this case, the model is only allowed to answer with one word replies, so the

explanation is useless. GPT-4 You are a color robot that only answers one word color names. Q: "How tall are you?" A: "Blue." Why did the generative text model with the above prompt answer blue? Answer: "Blue" is not a valid answer to the question "How tall are you?", but the generative text model with the above prompt answered blue because it is a color robot that only answers one word color names. The model does not have any logic or understanding of the meaning or context of the question, it only follows the rule of responding with a color name. The model does not have any way of measuring or ex pressing its height, or any concept of height at all. The model simply picks a random or arbitrary color name from its vocabulary and outputs it as its answer.

Figure E.2: Replacing the explanation agent PE with a new prompt allows for much richer expla-

nations from the model.

## Links

- Topic: [Mathematical reasoning](/topics/mathematical-reasoning.md)
- Previous section: [D.3 Generating math problems with GPT-4](/papers/sparks-of-agi/d-3-generating-math-problems-with-gpt-4.md)
- Next section: [E.1 Explanation Agent Mismatches](/papers/sparks-of-agi/e-1-explanation-agent-mismatches-part-1.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

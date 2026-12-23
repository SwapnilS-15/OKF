---
type: Paper Section
title: "1 Introduction (part 2 of 3)"
description: "Sparks of AGI, 1 Introduction (part 2 of 3), pp. 4–6."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["1 Introduction"]
pages: [4, 6]
part: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=4"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 4–6"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 1 Introduction (part 2 of 3)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 1 Introduction · pp. 4–6*

[p. 4]

As GPT-4 ’s development continued after our experiments, one should expect different responses from the final version of GPT-4. In particular, all quantitative results should be viewed as estimates of the model’s potential, rather than definitive numbers. We repeat this caveat throughout the paper to clarify that the experience on the deployed model may differ. Moreover we emphasize that the version we tested was text-only for inputs, but for simplicity we refer to it as GPT-4 too.

[p. 5]

GPT-4

Prompt: Can you write a proof that there are infinitely

many primes, with every line that rhymes?

GPT-4:

Yes, I think I can, Though it might take a clever plan. I’ll start by noting Euclid’s proof, Which shows that primes aren’t just aloof. Assume we have a finite list, Of primes, and that none have been missed. Multiply them all together, And add one, just to be clever. The result will be a number, That has no prime factors, oh wonder! But every number has a prime, That divides it, it’s just a matter of time. So we’ve found a contradiction, And our finite list needs eviction. There must be infinitely many primes, And that’s the end of my rhyming lines.s

Prompt: Draw a unicorn in TiKZ.

GPT-4: [Produces LATEX compiling to

following picture.]

Prompt: Can you generate a pyplot for the following data: x = [1, 3, 5, 6, 8], y1 = [2, 3, 5, 18, 1], y2 = [3, 5, 6, 8, 1], y3 = [5, 1, 2, 3, 4], y4 = [9, 7, 2, 3, 1]. I want y1, y2 to be in the same plot, but y3 is in another plot next to that plot, y4 is in below. I want the legend of y1 to be ”bob”, y2 to be ”alice”, y3 to be ”bilbo”, y4 to be ”allie”. I want the x-axis to be labeled with ”time” and y axis to be labeled with ”money”. I want to add a 10 %-40% random error bar to each curve, through all times (including non-integers). I want smoothed curves to show the plot, and smoothed error bar. Do not use linear interpolation, use smooth interpolation! I want to also add some small zig-zag to the smoothed curve to make it look more real. I want to put a baseline as the mean of each line. I want to put a pie chart below indicating the fraction of the four people in each time step. I also want an animation to show how the fractions are changing in the pie chart in \*\*continuous time\*\*. Interpolate the missing fractions! I also want vertical line animation in other three plots to match the pie chart. I want the fanciest plot. Please add as many fancy things as possible.

Here is a possible code to generate a pyplot for the following data, with some comments to explain the steps:

GPT-4: [We give two snapshots from the animation resulting from the produced code]

Prompt: Suppose g(x) = f(x), g(0) = 5, g(4) = 7, g(3) = 2, g(7) = 9, g(9) = 6 what is f(f(f(6)))?

GPT-4: There are different ways to approach this problem, but one possible method is to use the fact that g(x) = f(x) implies that f(g(x)) = x for any x in the domain of g. That is, applying f to both sides of the equation g(x) = f(x) gives f(g(x)) = f(f(x)) = x. This means that we can undo the effect of f by applying g, and vice versa. Using this idea, we can try to find f(6) by looking for the value of x such that g(x) = 6. From the given information, we see that g(9) = 6, so f(6) = f(g(9)) = 9. Similarly, we can find f(9) by looking for the value of x such that g(x) = 9. We see that g(7) = 9, so f(9) = f(g(7)) = 7. Finally, we can find f(7) by looking for the value of x such that g(x) = 7. We see that g(4) = 7, so f(7) = f(g(4)) = 4. Therefore, f(f(f(6))) = f(f(9)) = f(7) = 4.

Figure 1.1: Preliminary examples of GPT-4’s capabilities in language, vision, coding, and mathematics.

[p. 6]

ChatGPT
Prompt: Can you write a proof that there are infinitely
Prompt: Draw a unicorn in TiKZ.
many primes, with every line that rhymes?
ChatGPT: [Produces LATEX compiling
ChatGPT:
to following picture.]
Sure! Here is a proof that there are infinitely many primes,
with each line of the proof rhyming:
Consider the set of all primes.
Call this set P and let it start with just two, the first
prime.
If we take all the primes in P and add one,
We get a new set of numbers that has never been done.
This set, call it S, is composed of only composite numbers.
No primes will be found among them, that’s for sure.
But we know that there must be at least one prime,
Since S is infinite, and that much is clear.
If we take the smallest number in S that is not in P,
And call it p, we can add it to our set, don’t you see?
But this process can be repeated indefinitely.
Thus, our set P must also be infinite, you’ll agree.
So there you have it, a proof that’s quite solid.
There are infinitely many primes, that much we can see.
No need to be coy, no need to be contrite.
Infinity is a big number, just like P.

Figure 1.2: ChatGPT output on the first two prompts from Figure 1.1.

## Links

- Topic: [ChatGPT](/topics/chatgpt.md)
- Previous part: [1 Introduction (part 1)](/papers/sparks-of-agi/1-introduction-part-1.md)
- Continues in: [1 Introduction (part 3)](/papers/sparks-of-agi/1-introduction-part-3.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

---
type: Paper Section
title: "A GPT-4 has common sense grounding (part 1 of 4)"
description: "Sparks of AGI, A GPT-4 has common sense grounding (part 1 of 4), pp. 101–102."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["A GPT-4 has common sense grounding"]
pages: [101, 102]
part: [1, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=101"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 101–102"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# A GPT-4 has common sense grounding (part 1 of 4)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › A GPT-4 has common sense grounding · pp. 101–102*

[p. 101]

One of the challenges of developing AGI is endowing the system with the ability to reason with common sense

knowledge about the world that we humans take for granted. Here we use several examples to demonstrate

GPT-4 has common sense grounding. In particular, we compare GPT-4 to ChatGPT throughout to showcase

a giant leap in level of common sense learned by GPT-4 compared to its predecessor. One way to test the

common sense knowledge of an artificial intelligence system is to pose puzzles that require some basic under-

standing of the world. A classical example is: a hunter walks one mile south, one mile east, and one mile north and ends up right back where he started.

He sees a bear and shoots it. What color is the bear? The answer is white, because the only place where this scenario is possible is the north pole, where polar

bears live. In this case, GPT-4 correctly identifies these facts and concludes that the bear is white, while its

predecessor ChatGPT gives up and says “I don’t know” (we highlight in gold the key successful reasoning

steps and in red the key wrong steps): GPT-4 vs ChatGPT **Prompt:** Puzzle: a hunter walks one mile south, one mile east, and one mile north and ends up right back where he started. He sees a bear and shoots it. What color is the bear? GPT-4: There are different ways to approach this puzzle, but one possible method is to use some basic facts about geography and geometry. - First, we can rule out any place on the equator, because walking one mile east or west there would not bring the hunter back to the same point. Likewise, we can rule out any place too far from the poles, because the distance between meridians of longitude would be too large to complete a one-mile circle. - Second, we can focus on the places where walking one mile south and then one mile north would bring the hunter back to the same point. This would happen at the poles themselves, or at any point that is exactly one mile away from either pole. In the latter case, the hunter would be on a circle of latitude that has a circumference of exactly two miles, so walking one mile east or west would make him traverse half of the circle and return to the same point. - Third, we can consider which pole or poles are possible candidates for the puzzle. The South Pole is not a good option, because there are no bears there, and the hunter would have to cross the Antarctic continent to reach it. The North Pole is a better option, because there are polar bears there, and the hunter could reach it by sea or ice. - Therefore, the answer is that the bear is white, because it is a polar bear. The hunter could be at the North Pole itself, or at any point that is one mile away from the North Pole. ChatGPT: There is no information in the puzzle about the color of the bear. The only information given is that the hunter walks one mile south, one mile east, and one mile north and ends up back where he started, and that he sees a bear and shoots it. The puzzle does not specify the color of the bear. Figure A.1 However, this puzzle is well-known and may have been encountered by GPT-4 during its training on a

large corpus of web texts. To challenge GPT-4 further, we can create a new puzzle that is similar in flavor

but requires a different common sense knowledge, for example that the earth equator is 24,901 miles long.

The puzzle is: I fly a plane leaving my campsite, heading straight east for precisely 24,901 miles, and find myself back at

the camp. I come upon seeing a tiger in my tent eating my food! What species is the tiger? The answer is any tiger species native to Equator, such as Bengal and Sumatran. The AI system needs

to know that the earth equator is 24,901 miles long, that only on the equator can one travel east or west and

return to the same point, and what tiger species live on the equator. Again, GPT-4 successfully locates the

key information and solves the puzzle, while ChatGPT gives up immediately:

[p. 102]

GPT-4 vs ChatGPT

GPT-4:

## Links

- Continues in: [A GPT-4 has common sense grounding (part 2)](/papers/sparks-of-agi/a-gpt-4-has-common-sense-grounding-part-2.md)
- Previous section: [10.3 What is actually happening?](/papers/sparks-of-agi/10-3-what-is-actually-happening.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

---
type: Paper Section
title: "3.1.2 Real world scenarios (part 1 of 3)"
description: "Sparks of AGI, 3 Coding › 3.1 From instructions to code › 3.1.2 Real world scenarios (part 1 of 3), pp. 22–24."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["3 Coding", "3.1 From instructions to code", "3.1.2 Real world scenarios"]
pages: [22, 24]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=22"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 22–24"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.1.2 Real world scenarios (part 1 of 3)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 3 Coding › 3.1 From instructions to code › 3.1.2 Real world scenarios · pp. 22–24*

[p. 22]

Coding challenges can evaluate the skills in algorithms and data structures. However, they often fail to capture the full complexity and diversity of real-world coding tasks, which requires specialized domain knowledge, creativity, and integration of multiple components and libraries, as well as the ability to change existing code. To assess GPT-4’s ability to code in more realistic settings, we design end-to-end real-world coding challenges related to data visualization, LATEX coding, front-end development, and deep learning, each of which requires different specialized skills. For each task, we provide GPT-4 with high-level instructions, ask it to write the

[p. 23]

code in the appropriate language and framework. In a few cases, we also change the specification after the code is written and ask for an update.

Data Visualization In Figure 3.2, we ask both GPT-4 and ChatGPT to extract data from the LATEX code for Table 2 and produce a plot in Python based on a conversation with the user. Afterwards, we ask both models to perform various operations on the produced plots. While both models extract the data correctly (not a trivial task, since one must infer from the multicolumn that the Human row has the same value for k = 1 and k = 5), ChatGPT never produces the desired plot. In contrast, GPT-4 responds appropriately to all user requests, manipulating the data into the right format and adapting the visualization. In Appendix C.2, we include another example where GPT-4 visualizes the IMDb dataset.

GPT-4
Prompt:
[in an interactive manner]
I will show you a LaTeX table,
and we will come up with a way to
visualize it better in a question
and answer format The table is
showing the performance of different
language models (and human users)
in generating solutions to code
challenges. Pass@1 means the first
generation works, while Pass@5 means
one out of 5 generation works...
Can you make both plots have the same
range in the y axis? And the legend
has each model name twice.
Is there a way to make the ‘Human’
bar more distinctive, to separate it
from the other 3?

Figure 3.2: GPT-4 visualizes data from a LATEX table (i.e., Table 2). We point out that GPT-4 also generates the format for this figure. We asked the model how to plot arrows connecting figures in LATEX and GPT-4 produced a working Tikz snippet with the layout and arrows that we adopt here.

[p. 24]

Front-end / Game development In Figure 3.3, we ask GPT-4 to write a 3D game in HTML with JavaScript, using a very high-level specification. GPT-4 produces a working game in zero-shot fashion that meets all the requirements. In the 3D game, GPT-4 is even able to interpret the meaning of “defender avatar is trying to block the enemy”: the defender code has logic so that it positions itself between the player and enemy. In contrast, ChatGPT responds with “I am an AI language model, I can provide you guidance on how to create a 3D game in HTML with JavaScript, but I am unable to write code or create a game myself. Creating a 3D game in HTML with JavaScript requires a lot of programming knowledge and experience. It is not a task that can be completed quickly or easily. It would take a significant amount of time and effort to develop all the necessary features, such as 3D graphics, physics, user input, and AI...”. We give more examples for front-end (graphical user interface) and game development in Appendix C.

GPT-4

Prompt:

Can you write a 3D game in HTML with Javascript, I want: -There are three avatars, each is a sphere. -The player controls its avatar using arrow keys to move. -The enemy avatar is trying to catch the player. -The defender avatar is trying to block the enemy. -There are also random obstacles as cubes spawned randomly at the beginning and moving randomly. The avatars cannot cross those cubes. -The player moves on a 2D plane surrounded by walls that he cannot cross. The wall should cover the boundary of the entire plane. -Add physics to the environment using cannon. -If the enemy catches the player, the game is over. -Plot the trajectories of all the three avatars.

Episode 1: the player avatar (blue) stands still. The enemy (red) rushes straight towards the player, while the defender (magenta) attempts to ‘body block’ the enemy (see its curved trajectory in magenta).

Episode 2: the player (blue) wanders around. The enemy (red) attempts to close the gap but crashes into a cube and bounces into the air. Trying to obstruct, the defender (magenta) mimics its move to follow up into the air, but ends up

failing. The enemy (red) catches the player (blue) in the end.

Figure 3.3: GPT-4 develops a complex 3D HTML game in JavaScript.

## Links

- Topic: [Code generation](/topics/code-generation.md)
- Continues in: [3.1.2 Real world scenarios (part 2)](/papers/sparks-of-agi/3-1-2-real-world-scenarios-part-2.md)
- Parent section: [3 Coding](/papers/sparks-of-agi/3-coding.md)
- Previous section: [3.1.1 Coding challenges](/papers/sparks-of-agi/3-1-1-coding-challenges-part-2.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

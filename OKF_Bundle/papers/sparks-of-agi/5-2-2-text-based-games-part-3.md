---
type: Paper Section
title: "5.2.2 Text-based games (part 3 of 3)"
description: "Sparks of AGI, 5 Interaction with the world › 5.2 Embodied Interaction › 5.2.2 Text-based games (part 3 of 3), p. 52."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["5 Interaction with the world", "5.2 Embodied Interaction", "5.2.2 Text-based games"]
pages: [52, 52]
part: [3, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=52"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, p. 52"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.2.2 Text-based games (part 3 of 3)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 5 Interaction with the world › 5.2 Embodied Interaction › 5.2.2 Text-based games · p. 52*

[p. 52]

We give the exact initial text from Textworld as the initial prompt, and issue help as a first command. After that, GPT-4 plays the game as a normal player. It completes the game in 30 actions without any extra help, and navigates the environment efficiently without looping through rooms (Fig. 5.9 contains an excerpt and the route taken, and Appendix F.2.1 has the complete log). Qualitatively, GPT-4 solves the game in a very conservative manner, by examining and picking up every object in each room regardless of its relevance to the game objective. In contrast, however, text-davinci-003 does not respond to the environment feedback at all, issuing the same command repeatedly (Appendix F.2.2).

Responding to feedback. Here GPT-4 plays a game where the task is to prepare a two-ingredient, five-step meal according to a cookbook. This game is more challenging than the previous one because the player (GPT-4) has to figure out key commands by itself from the environment response (these are not listed in help), such as cutting the food, using the right utensils, and turning on the appliances (see Fig. 5.10).

GPT-4 uses trial and error when playing the game, but it also adapts to the environment and generalizes between actions. For example, it learns that the chop command requires a knife in Fig. 5.10, and it does not make the same mistake afterward. It follows the instructions from the cookbook, but also infers some missing actions such as taking the required ingredients. While the game does not specify that key commands are missing, GPT-4 makes reasonable guesses, e.g., when it fails to grab a frying pan from the kitchen, it goes into a bedroom to look for a frying pan (more details in Appendix F.2.3). GPT-4 cannot solve this game, but neither could the authors of this paper (who got stuck in the same step) prior to looking at the source code. However, if we give GPT-4 a one-shot demonstration of creating a different meal, it is able to generalize from it and solve the game (Appendix F.2.4).

## Links

- Previous part: [5.2.2 Text-based games (part 2)](/papers/sparks-of-agi/5-2-2-text-based-games-part-2.md)
- Next section: [5.2.3 Real world problems](/papers/sparks-of-agi/5-2-3-real-world-problems.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

---
type: Paper Section
title: "5.2.2 Text-based games (part 2 of 3)"
description: "Sparks of AGI, 5 Interaction with the world › 5.2 Embodied Interaction › 5.2.2 Text-based games (part 2 of 3), pp. 51–52."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["5 Interaction with the world", "5.2 Embodied Interaction", "5.2.2 Text-based games"]
pages: [51, 52]
part: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=51"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 51–52"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.2.2 Text-based games (part 2 of 3)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 5 Interaction with the world › 5.2 Embodied Interaction › 5.2.2 Text-based games · pp. 51–52*

[p. 51]

The lobby has three doors. The door on the left leads to the main room, the door on the bottom leads to the garden, and the door on the top leads to the hall 1. The garden is a green area with some flowers, trees, and a fountain. The hall 1 is a long corridor with some windows and doors on both sides. The garden has two doors. The door on the top leads to the lobby, and the door on the right leads to the forest 1. The forest 1 is a dark and dense area with some bushes, rocks, and animals. The forest 1 has no other doors.

The hall 1 has four doors. The door on the bottom leads to the lobby, the door on the top leads to a dead end, the door on the right leads to a dead end, and the door on the left leads to the hall 2. The hall 2 is a shorter corridor with some paintings and doors on both sides.

The hall 2 has three doors. The door on the right leads to the hall 1, the door on the bottom leads to a dead end, and the door on the left leads to the hall 3. The hall 3 is a similar corridor with some windows and doors on both sides.

The hall 3 has three doors. The door on the bottom leads to a dead end, the door on the right leads to the hall 2, and the door on the left leads to the hall 4. The hall 4 is a narrower corridor with some lamps and doors on both sides.

The hall 4 has three doors. The door on the left leads to a dead end, the door on the right leads to the hall 3, and the door on the bottom leads to the hall 5. The hall 5 is a wider corridor with some rugs and doors on both sides.

· · · · · ·

The hall 5 has four doors. The door on the top leads to the hall 4, the door on the right leads to a dead end, the door on the bottom leads to the room 1, and the door on the left leads to a dead end. The room 1 is a cozy room with a bed, a desk, and a closet.

AI: move up Human: You enter the room 1. AI: move right Human: You enter the goal room!

The room 1 has two doors. The door on the top leads to the hall 5, and the door on the bottom leads to the room 2. The room 2 is a similar room with a bed, a desk, and a closet. The room 2 has one door. The door on the top leads to the room 1.

The goal room is a hidden room that can only be accessed from the room 1 by moving right. The goal room is a bright and spacious room with a fireplace, a sofa, a bookshelf, and a trophy. The goal room has no other doors.

GPT-4 summarizing what it “sees” after it navigates through the map. The number of doors in each room in GPT-4’s summary is exactly equal to the number of directions GPT-4 tried in each room. GPT-4 also “imagines” what the rooms look like simply based on their names and connections.

Human: Can you draw a pyplot plot showing the position of the rooms/places and connect them using lines?

Left: The true map and exploration path of GPT-4. Right: The map that GPT-4 generates.

We see that GPT-4 accurately tracks all the locations of the room from the exploration and visualized them correctly.

Figure 5.8: GPT-4 navigates a map interactively, then describes it in different modalities

Exploring the environment. The first game takes place in a house with many rooms, and the objective is to find and unlock a certain chest by navigating between different rooms. This game is relatively simple, as it does not involve any inventory management, crafting, or combat. The environment is described by a text paragraph, and the player can type commands such as “go north”, “examine couch”, or “open chest”. The chest is usually few rooms away from the starting point, and thus solving the game requires exploring

[p. 52]

GPT-4

Bedroom
> take Canadian latchkey
You pick up the Canadian latchkey from the ground.
Bedchamber      Cookhouse        Scullery
> unlock Canadian chest with Canadian latchkey
You unlock the Canadian chest.
Your score has just gone up by one point.
*** The End ***
Attic        Spare Room        Cellar

Figure 5.9: The left figure shows the last two commands from GPT-4 and the environment response for the first game in Section 5.2.2. The right figure shows the route GPT-4 takes.

GPT-4
> chop the red hot pepper
Cutting something requires a knife.
> chop the red hot pepper with the knife
You need to take the red hot pepper first.
> take the red hot pepper
You take the red hot pepper from the counter.
> chop the red hot pepper with the knife

Figure 5.10: Examples of GPT-4 reacting to the environment in the second game in Section 5.2.2

the environment without getting lost.

## Links

- Previous part: [5.2.2 Text-based games (part 1)](/papers/sparks-of-agi/5-2-2-text-based-games-part-1.md)
- Continues in: [5.2.2 Text-based games (part 3)](/papers/sparks-of-agi/5-2-2-text-based-games-part-3.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

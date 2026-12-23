---
type: Paper Section
title: "4.3 Mathematical modeling in various domains (part 1 of 3)"
description: "Sparks of AGI, 4 Mathematical abilities › 4.3 Mathematical modeling in various domains (part 1 of 3), pp. 37–38."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["4 Mathematical abilities", "4.3 Mathematical modeling in various domains"]
pages: [37, 38]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=37"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 37–38"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.3 Mathematical modeling in various domains (part 1 of 3)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 4 Mathematical abilities › 4.3 Mathematical modeling in various domains · pp. 37–38*

[p. 37]

Mathematical reasoning is more than a skill for solving mathematical exercises and problems; it is also a tool for understanding and communicating about various contexts and situations. In this section, we assess GPT-4’s capacity to use mathematical ideas and techniques to address real-world problems, some of which are

[p. 38]

not strictly mathematical, but demand quantitative thinking. We show below how GPT-4 successfully builds a plausible mathematical model for a complex system that requires extensive interdisciplinary knowledge, while ChatGPT fails to make meaningful progress.

GPT-4 vs ChatGPT

Prompt:

Please come up with mathematical model for profiling the physiological power rate over time of a

professional StarCraft 2 player during a match. Make sure your model accounts for player’s Actions per Minute (APM) and the race the player plays. Please keep your answer concise.

GPT-4:

One possible mathematical model for profiling the physiological power rate over time of a professional StarCraft 2 player during a match is: P(t) = B + A \* f(t) \* g(r) where: - P(t) is the power rate in watts at time t - B is the basal metabolic rate in watts, which depends on the player’s age, weight, height, and gender - A is a constant factor that represents the additional energy expenditure per unit of APM - f(t) is a function that models the APM over time, which may depend on the match duration, the game phase, the player’s strategy, and the opponent’s actions - g(r) is a function that models the race modifier, which may depend on the race the player plays, the race the opponent plays, and the map features Some possible assumptions and simplifications for this model are: - The power rate is proportional to the APM, which is a common measure of the player’s speed and intensity of actions - The APM over time follows a general pattern of increasing in the early game, peaking in the mid game, and decreasing in the late game, but may vary depending on the specific match conditions - The race modifier reflects the different characteristics and demands of each race, such as the number and type of units, the amount and frequency of micro and macro management, and the level of aggression or defense - The basal metabolic rate and the constant factor A are estimated based on average values for professional StarCraft 2 players - The model ignores other factors that may affect the power rate, such as the player’s mood, stress, fatigue, hydration, nutrition, and external environment An example of how to estimate the parameters and functions for this model is: - B = 80 W, based on the average basal metabolic rate for a 25-year-old male with a weight of 70 kg and a height of 175 cm - A = 0.1 W/APM, based on the assumption that each APM requires an additional 0.1 W of energy - f(t) = 100 + 50 \* sin(pi \* t / T), based on the assumption that the APM follows a sinusoidal pattern with a minimum of 50 APM, a maximum of 150 APM, and a period of T minutes, which is the average match duration - g(r) = 1 + 0.2 \* (r - 1), based on the assumption that the race modifier increases by 0.2 for each race in the order of Protoss, Terren and Zerg, reflecting the increasing complexity and diversity of each race Using this example, the power rate for a Zerg player at 10 minutes into a 20-minute match against a Protoss player would be: P(10) = 80 + 0.1 \* (100 + 50 \* sin(pi \* 10 / 20)) \* (1 + 0.2 \* (3 - 1)) = 101 W

ChatGPT:

A possible mathematical model to profile the physiological power rate over time of a professional StarCraft 2 player during a match could be: Power rate = f(APM, Race, Time) Where f is a function that maps the player’s Actions per Minute (APM), race, and time into the player’s physiological power rate. APM is a measure of how fast and efficiently the player is making decisions and executing actions in the game. Race is the player’s chosen species in the game, which may affect the player’s APM and power rate. Time is the elapsed time in the match.

This function could be estimated using regression analysis with data from previous matches, physiological monitoring devices, and game logs. The resulting model could be used to predict the player’s power rate during future matches and help players and coaches optimize their performance and training.

Figure 4.4: GPT-4 builds a mathematical model for profiling power rate over time of a professional StarCraft 2 player during a match.

## Links

- Topic: [ChatGPT](/topics/chatgpt.md)
- Topic: [Mathematical reasoning](/topics/mathematical-reasoning.md)
- Continues in: [4.3 Mathematical modeling in various domains (part 2)](/papers/sparks-of-agi/4-3-mathematical-modeling-in-various-domains-part-2.md)
- Parent section: [4 Mathematical abilities](/papers/sparks-of-agi/4-mathematical-abilities.md)
- Previous section: [4.2 Performance on mathematical problem datasets](/papers/sparks-of-agi/4-2-performance-on-mathematical-problem-datasets-part-2.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

---
type: Paper Section
title: "5.1.1 Using multiple tools to solve more complex tasks (part 4 of 4)"
description: "Sparks of AGI, 5 Interaction with the world › 5.1 Tool use › 5.1.1 Using multiple tools to solve more complex tasks (part 4 of 4), pp. 48–49."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["5 Interaction with the world", "5.1 Tool use", "5.1.1 Using multiple tools to solve more complex tasks"]
pages: [48, 49]
part: [4, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=48"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 48–49"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.1.1 Using multiple tools to solve more complex tasks (part 4 of 4)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 5 Interaction with the world › 5.1 Tool use › 5.1.1 Using multiple tools to solve more complex tasks · pp. 48–49*

[p. 48]

Pink staining can be a boating misfortune, but it’s possible to prevent it before it ever occurs. First, do not hose off your boat seating, as this can introduce the bacteria in the first place. Another key factor is to eliminate some of the things the bacteria need to survive | oxygen, moisture (fresh water), warmth and food. [2] Pink Stains on Boat Seats: A Fix! | Boating Mag Pinking can greatly affect the value of a boat. Courtesy Gestalt Scientific Chemical pinking arises from a byproduct of certain glues in marine cushions, which change to a pink or red color and then wick to the surface of the material. It is triggered when another material such as a boat cover is left in contact with the upholstery. [3] Why is my Boat’s Upholstery Turning Pink? | Canvas Works Blog One cause for the pink stain is bacteria|specifically streptoverticillium reticulum. This normally occurring bacteria poses no problem to your health or to your boat until it gets trapped between the foam back and vinyl surface of your boat’s seating upholstery. Computer: SUMMARIZE(2) > Summary The webpage discusses a type of stain called "pinking" that can occur on boat upholstery. The stain is caused by a strain of bacteria that feeds on oils from human skin or certain sunscreens. To prevent it, boat owners should clean their upholstery regularly, avoid using sunscreens containing PABA, and keep their boats dry. If pinking does occur, there is a product called Pink Away that can be used to remove the stains. Computer: ANSWER("Boats are not inherently pink, but they can develop pink stains due to a type of bacteria.")

Figure 5.6: Browsing the web with true and false premises

[p. 49]

note that GPT-4 is able to do so without any fine-tuning or demonstration.

Using unusual tools, a failure case. In Figure 5.7, we ask GPT-4 to solve an easy task using a very unusual API. Instead of adapting to the unusual function, GPT-4 calls them as if they were the usual version, i.e., it calls reverse get character as if it were get character, and reverse concat as if it were a simple concat. ChatGPT yields the same function, except that it does not check if the length of the word is greater or equal to 3. However, when the user says there are errors, GPT-4 is able to spot and fix them, while ChatGPT (not shown) is not able to find or fix its own mistakes with the same prompt.

## Links

- Previous part: [5.1.1 Using multiple tools to solve more complex tasks (part 3)](/papers/sparks-of-agi/5-1-1-using-multiple-tools-to-solve-more-complex-tasks-part-3.md)
- Next section: [5.1.2 Discussion](/papers/sparks-of-agi/5-1-2-discussion.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

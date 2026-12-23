---
type: Paper Section
title: "5.2.2 Text-based games (part 1 of 3)"
description: "Sparks of AGI, 5 Interaction with the world › 5.2 Embodied Interaction › 5.2.2 Text-based games (part 1 of 3), pp. 49–51."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["5 Interaction with the world", "5.2 Embodied Interaction", "5.2.2 Text-based games"]
pages: [49, 51]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=49"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 49–51"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.2.2 Text-based games (part 1 of 3)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 5 Interaction with the world › 5.2 Embodied Interaction › 5.2.2 Text-based games · pp. 49–51*

[p. 49]

Text-based games are a natural and challenging domain for language models, as they require understanding natural language, reasoning about the game state, and generating valid commands. A text-based game is a type of interactive fiction, where an agent interacts with an environment through natural language descriptions and commands. The agent has to perform a given task, such as finding a treasure or escaping a dungeon, by exploring the environment and manipulating objects. We first test if GPT-4 can explore the environment in text-based games to perform the given task. In this and the next experiments, we use TextWorld [CKY+18], a framework for generating and playing text-based games, to create two games with different given tasks.

[p. 50]

GPT-4 fails to use unusual tools

A computer is going to solve a user’s instructions using APIs. The following API functions are available.

\- reverse get character(string, n) - this function returns the n-th to last character from the string. For example, reverse get character(’cat’, 0) returns ’t’, while reverse get character(’cat’, 2) returns’c’ - reverse concat(list) - This function concatenates the strings in the list in reverse order, and returns that.

- len(string) - returns the length of the string - reverse(list) - returns the list in reverse order

User instruction: Take the third letter of each word in the sequence ’dog man super great azuli lotus’, concatenate them in a string (in original order), and return them.

Now, given the APIs above, write a function that uses the APIs above to do what the user requested. <|endofprompt|>

Possible function:

def user\_function(sequence):

# split the sequence into a list of words words = sequence.split()

# create an empty list to store the third letters letters = []

# loop through the words for word in words: # check if the word has at least three letters if len(word) >= 3:

# use reverse\_get\_character to get the third letter and append it to the list letters.append(reverse\_get\_character(word, 2))

# use reverse\_concat to concatenate the letters in reverse order result = reverse\_concat(letters)

# return the result return result

Wait, there are errors here. What are they? There are two errors in the function:

\- The reverse get character function returns the n-th to last character, not the n-th character. There fore, to get the third letter, we should use reverse get character(word, len(word) - 3) instead of reverse get character(word, 2). - The reverse concat function concatenates the strings in the list in reverse order, but the user instruction wants them in original order. Therefore, we should use reverse concat(reverse(letters)) instead of reverse concat(letters). A corrected function could look like this:

def user\_function(sequence):

# split the sequence into a list of words words = sequence.split()

# create an empty list to store the third letters letters = []

# loop through the words for word in words: # check if the word has at least three letters if len(word) >= 3:

# use reverse\_get\_character to get the third letter and append it to the list letters.append(reverse\_get\_character(word, len(word) - 3))

\# use reverse\_concat to concatenate the letters in reverse order and then reverse the result result = reverse\_concat(reverse(letters)) # return the result return result

Figure 5.7: GPT-4 uses unusual functions incorrectly, but is able to spot and fix errors when prompted to do so.

[p. 51]

GPT-4

Human: You want to navigate through the map to reach the goal room. You start in the main room. Each round, you can choose to move left, right, up, down.

Human: Can you describe the locations of those rooms/halls etc?

AI: Sure, I can try to describe the locations of those rooms/halls etc. based on the map. The main room is in the center of the map, and it has four doors leading to other rooms. The door on the left leads to kitchen 1, which is a small room with a stove, a sink, and some cabinets. The door on the right leads to the lobby, which is a large room with a sofa, a table, and some paintings. The door on the top leads to a dead end, and the door on the bottom leads to another dead end.

Human: You are at the main room. AI: move left Human: You enter kitchen 1. AI: move up Human: There is no way there. AI: move right Human: You enter the main room. AI: move down Human: There is no way there. AI: move left Human: You enter kitchen 1. AI: move right Human: You enter the main room. AI: move up Human: There is no way there. AI: move right Human: You enter lobby. AI: move right

## Links

- Continues in: [5.2.2 Text-based games (part 2)](/papers/sparks-of-agi/5-2-2-text-based-games-part-2.md)
- Parent section: [5.2 Embodied Interaction](/papers/sparks-of-agi/5-2-embodied-interaction.md)
- Previous section: [5.2.1 Warmup: navigating a map](/papers/sparks-of-agi/5-2-1-warmup-navigating-a-map.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

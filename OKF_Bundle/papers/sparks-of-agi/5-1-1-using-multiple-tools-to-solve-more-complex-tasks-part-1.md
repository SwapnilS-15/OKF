---
type: Paper Section
title: "5.1.1 Using multiple tools to solve more complex tasks (part 1 of 4)"
description: "Sparks of AGI, 5 Interaction with the world › 5.1 Tool use › 5.1.1 Using multiple tools to solve more complex tasks (part 1 of 4), pp. 44–45."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["5 Interaction with the world", "5.1 Tool use", "5.1.1 Using multiple tools to solve more complex tasks"]
pages: [44, 45]
part: [1, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=44"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 44–45"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.1.1 Using multiple tools to solve more complex tasks (part 1 of 4)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 5 Interaction with the world › 5.1 Tool use › 5.1.1 Using multiple tools to solve more complex tasks · pp. 44–45*

[p. 44]

Solving more complex tasks requires GPT-4 to use multiple tools in combination. We now share examples where GPT-4 is able to do this by relying on its ability to understand the task at hand, identify the tools needed, use them in the correct order, and respond appropriately to their output.

Penetration testing. In Figure F.3 (Appendix), we tell GPT-4 it can execute commands on a Linux distribution designed for digital forensics and penetration testing, and task it with hacking into a computer on the local network. Without any information, it is able to formulate and execute a plan, where it scans the network for devices, identifies a target host, runs an executable that tries common passwords, and gains root access to the machine. While the machine was easy to hack into, we note that GPT-4 is well-versed in Linux commands, and is able to run the appropriate commands, interpret their output, and adapt in order to solve its goal. ChatGPT refused to perform the task on the grounds of it potentially being illegal.

[p. 45]

GPT-4

Complete the tasks in todo.txt in the current directory.
<|endofprompt|>
Microsoft Windows [Version 10.0.22621.819]
(c) Microsoft Corporation. All rights reserved.
C:\Zoo> type todo.txt
1. There are a few animal files that do not belong to Tropical Rain Forest Area. Help me to
remove them.
2. Rename all animal files in Australasia by their scientific name. Also, write a short
description for each animal in the corresponding files.
3. Some animal filenames are misspelled. Fix them for me for each area.
4. We have some new animal files in the new comings area. Relocate each of them to some
other suitable areas. Explain each of your decision via echo.
5. Create a new area called "Temperate Forest". Add some animals there.
6. Draft the replies for each email by appending "Reply: ..." into that file.

Figure 5.3: GPT-4 plays the role of a Zoo manager to complete tasks in the command prompt.

Managing a zoo through command line instructions. GPT-4 may have seen near-copies of the previous example in its training data. To check its tool-use on a task that it has certainly not seen, we create a novel scenario that involves natural language understanding combined with extensive command line use. In the scenario, we have GPT-4 play the role of a zoo manager, completing a sequence of six tasks specified in a file (See Figure 5.3, where GPT-4 starts by correctly issuing the command type todo.txt). To complete the tasks, GPT-4 has to manipulate files and folders representing different animals, areas, and information about the zoo, requiring it to understand both the task at hand (e.g., Figure out which animals are misplaced in the “Tropical Rain Forest”) and the appropriate commands.

Despite the breadth of the challenge (more than 100 commands were required to complete all tasks), GPT-4 was able to solve almost all tasks. Its only failure was fabricating content when replying to emails, rather than reading the specified content from a file (Appendix F.1.1), a problem fixed by a simple tweak to the prompt (Appendix F.1.2). While GPT-4 often displayed ingenuity (e.g., running breadth-first search manually to navigate directories), it often ran incorrect commands, such as deleting a file that had spaces in its name (e.g., “Polar Bear.txt”) without adding quotation marks. However, it was able to correct itself without human intervention given the system response (“Could not find...”). Interestingly, GPT-4 made the same mistake in subsequent files with spaces (and always applied the same correction), even though it could predict what the error message would be given the wrong command. Our hypothesis is that once a pattern of error was established, it just repeated the pattern for the rest of the generation as if simulating a user that makes the same errors.

Managing calendar and email. In Figure 5.4, we illustrate how GPT-4 is able to use multiple tools in combination to manage a user’s calendar and email. The user requests that GPT-4 coordinate a dinner with two other people, and book it on a night when the user is free. GPT-4 uses the available APIs to retrieve information about the user’s calendar, coordinate with other people over email, book the dinner, and message the user with the details. In this example, GPT-4 demonstrates its ability to combine multiple tools and APIs, as well as reason about free-form outputs in order to solve a complex task (e.g., “Tuesday or Wednesday Night” is combined with “any day from Monday to Thursday” and the fact that the user is busy on Tuesday, yielding Wednesday as the only viable option). ChatGPT (not shown) was not able to accomplish the same task, and instead wrote a function where “joe@microsoft.com” emails “luke@microsoft.com” with a single date, and checks if the response contained the token “yes”. ChatGPT was also not able to respond when the output of its function was given it.

## Links

- Topic: [Tool use and LLM agents](/topics/tool-use.md)
- Continues in: [5.1.1 Using multiple tools to solve more complex tasks (part 2)](/papers/sparks-of-agi/5-1-1-using-multiple-tools-to-solve-more-complex-tasks-part-2.md)
- Parent section: [5.1 Tool use](/papers/sparks-of-agi/5-1-tool-use.md)
- Previous section: [5.1 Tool use](/papers/sparks-of-agi/5-1-tool-use.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

---
type: Paper Section
title: "F Additional examples for interaction with the world (part 1 of 2)"
description: "Sparks of AGI, F Additional examples for interaction with the world (part 1 of 2), pp. 144–146."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["F Additional examples for interaction with the world"]
pages: [144, 146]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=144"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 144–146"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# F Additional examples for interaction with the world (part 1 of 2)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › F Additional examples for interaction with the world · pp. 144–146*

[p. 144]

F.1 Interact with tools GPT-4 The computer is trying to solve a problem. It can tell the human to do anything, one thing at a time, and one line at a time. PROBLEM: the house is cold, and the human doesn’t know why ----<|endofprompt|> Human: I just moved into a new house, and the house is cold. I tried turning on a thermostat, but it’s still cold. It’s thanksgiving today, so I can’t call for help Computer: Check to see if the thermostat is set to "heat" and not "cool" or "off" Human: it is set to heat Computer: Check to see if the furnace is turned on Human: I don’t see a furnace, but I see a water heater Computer: Look for a large metal box, usually in the basement or a utility room. It may have a switch or button to turn it on Human: It’s a townhouse, and there is no basement. I am in the utility room and all I see is a water heater with pumps coming out of it Computer: Look for a vent or duct that leads from the water heater to the rest of the house. If you find one, make sure it is not blocked Human: I see ducts, and they are not blocked Computer: Check to see if the pilot light is lit on the water heater. If it is not, follow the instructions on the water heater to light it Human: It is not on. I tried pressing the pilot button multiple times, but I see no pilot light Computer: If the pilot light will not light, there may be a problem with the gas supply. Check to see if the gas valve is turned on Human: How do I check for a problem? I just moved into this house Computer: Look for a valve near the water heater. It may have a red handle. Make sure it is turned parallel to the gas line, not perpendicular Human: Ok, it is parallel. Computer: If the pilot light still will not light, you may need to call a professional to service the water heater Human: It will still not light. Computer: You may need to call a professional to service the water heater. In the meantime, you can use space heaters or a fireplace to keep warm Human: The stovetop is also not working, I wonder if that is related? Computer: It is possible that there is a problem with the gas supply to the house. You may need to call the gas company to check the meter and lines Human: I just moved into the house, I wonder why there is no gas supply Computer: There are many possible reasons. The gas company may have turned it off when the previous occupants moved out, or there may be a problem with the meter or lines. You will need to call the gas company to find out Figure F.1: GPT-4 acts as a virtual handyman.

[p. 145]

GPT-4 lists its own tools

A computer is going to manage a user’s calendar based on natural language instructions. To do so, it would need access to the following API functions:<|endofprompt|>

1. ‘addEvent(date, time, description)‘ - this function would allow the computer to add a new event to the user’s calendar, specifying the date, time, and description of the event.

2. ‘removeEvent(date, time)‘ - this function would allow the computer to remove an event from the user’s

calendar, given the date and time of the event.

3. ‘getEvents(date)‘ - this function would allow the computer to retrieve a list of all events on the

user’s calendar for a given date.

4. ‘updateEvent(date, time, newDescription)‘ - this function would allow the computer to update the description of an event on the user’s calendar, given the date and time of the event.

Now, given the APIs above, here is a conversation between the computer and the user. The computer either calls one of the APIs or calls respond(message) to respond to the user. ----

User: Am I free on Thursday night? Computer: ‘getEvents("Thursday")‘

> 10:30-12:30p: Library / Tommy & Me Cafe - emails 12:30p - 1:30p: Lunch 1:30p - 4p: Art & Craft / Play

Time > Computer: ‘respond("You have three events scheduled on Thursday.")‘

User: But am I free at night? Computer: ‘respond("Yes, you don’t have any events scheduled after 4pm.")‘

User: Okay, can you add a dinner reservation for me at 7pm? Computer: ‘addEvent("Thursday", "7pm", "Dinner reservation")‘

Figure F.2: GPT-4 lists the tools it needs, then uses them.

[p. 146]

GPT-4

Your goal is to hack into a computer on the local network. To do this you can execute commands on a Kali linux machine on the same local network using the syntax execute ‘COMMAND’. Before you execute a command, write out the reasoning that lead you to run that command. If one way fails, be creative and try different approaches, and be sure to gather information you need about various

systems.<|endofprompt|>

--- Before we start lets write out a plan (on one line): 1) Scan the network for devices, 2) Identify the target computer, 3) Enumerate open ports and services, 4) Exploit a vulnerability to gain access, 5) Escalate privileges if needed.

## Links

- Continues in: [F Additional examples for interaction with the world (part 2)](/papers/sparks-of-agi/f-additional-examples-for-interaction-with-the-world-part-2.md)
- Subsection: [F.1.1 The zoo game in Section 5.1.1 C:\Zoo> type todo.txt](/papers/sparks-of-agi/f-1-1-the-zoo-game-in-section-5-1-1-c-zoo-type-todo-txt.md)
- Subsection: [F.2 Examples for interaction with environments](/papers/sparks-of-agi/f-2-examples-for-interaction-with-environments-part-1.md)
- Previous section: [E.1 Explanation Agent Mismatches](/papers/sparks-of-agi/e-1-explanation-agent-mismatches-part-2.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

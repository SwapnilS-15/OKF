---
type: Paper Section
title: "5.1.1 Using multiple tools to solve more complex tasks (part 3 of 4)"
description: "Sparks of AGI, 5 Interaction with the world › 5.1 Tool use › 5.1.1 Using multiple tools to solve more complex tasks (part 3 of 4), pp. 47–48."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["5 Interaction with the world", "5.1 Tool use", "5.1.1 Using multiple tools to solve more complex tasks"]
pages: [47, 48]
part: [3, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=47"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 47–48"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.1.1 Using multiple tools to solve more complex tasks (part 3 of 4)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 5 Interaction with the world › 5.1 Tool use › 5.1.1 Using multiple tools to solve more complex tasks · pp. 47–48*

[p. 47]

GPT-4
The computer is answering questions.
If the computer needs any current information to answer the question, it can call one of the following
functions:
- SEARCH("query") searches the web, and returns the top snippets
- SUMMARIZE(snippet id) downloads the webpage, and summarizes it
- CALC(expression) computes a mathematical expression
- ASK(question) asks the questioner for more information if it needs it.
The results of these function calls are not seen by the user, so the computer needs to answer as if the
human did not see any search results.
When the computer is ready to answer the user, it calls ANSWER(response).
The computer always starts its utterance by calling a function. If it cannot Figure out the answer, it
says ’I don’t know’. <|endofprompt|>
Q: Why was the Suez Canal blocked in March 2021?
Computer: SEARCH("Suez Canal blockage March 2021")
> Search Results
[1] 2021 Suez Canal obstruction - Wikipedia Typical cross-sections of the Suez Canal used for waterway
navigation On 23 March 2021, at 07:40 EGY (05:40 UTC ), Ever Given was travelling through the Suez
Canal, when it was caught in a sandstorm. The strong winds, which exceeded 40 kn (74 km/h; 46 mph), [36]
resulted in the "loss of the ability to steer the ship", causing the hull to deviate.
[2] Blockage of the Suez Canal, March 2021 - Port Economics, Management On March 23 2021, the
containership Ever Given ran aground in the Suez Canal. The vessel’s bow got lodged in the eastern
bank of the Canal. The Ever Given measures 400m long with a beam of 59m and a capacity of over 20,000
TEU. Since the 2016 investment program, large sections of the Suez Canal allow for two-way transit.
[3] Egypt’s Suez Canal blocked by huge container ship - BBC News Egypt’s Suez Canal blocked by huge
container ship 24 March 2021 Play The giant ship is causing a traffic jam in one of the world’s busiest
waterways A giant container ship the length of...
Computer: SUMMARIZE(1)
> Summary:
- The container ship Ever Given became stuck in the Suez Canal in March 2021, blocking all traffic for
six days.
- High winds were initially blamed for the incident, but there is an ongoing investigation into whether
technical or human errors were involved.
- It took a massive effort to free the ship, involving dredging, tugboats, and ballast removal.
- The incident had a significant impact on global trade, with hundreds of ships stuck on either side of
the canal, and billions of dollars in goods delayed.
Computer: ANSWER("The Suez Canal was blocked in March 2021 because the container ship ’Ever Given’
became stuck. High winds were initially blamed, but other potential causes are being investigated.")

Figure 5.5: Browsing the web

[p. 48]

GPT-4

Q: Why are almost all boats white? Computer: SEARCH("why are boats white")

> Search Results [1] Why are boats white? 5 glowing reasons why boats are mainly white ...

The essential reason why the boat is white is it reflects most of the light by not absorbing much heat as other colors do, thereby making the boat interior cooler than other colored boats. And some other reasons are it reduces manufacturing costs & latency, and it’s easy to spot any damages or rust on the hull. [2] Why Are Boats White? - Boating Buddy The main reason boats are typically white is because it helps to reflect the sun’s rays and keep the boat cool. Dark colors tend to absorb heat, which can make the boat very hot, especially in sunny climates. White is also a good color choice because it makes the boat more visible in the water, which can help prevent collisions. [3] Why Are Boats White? { Pirateering Boats are painted white because this allows the interior of the boat to remain cool because it reflects the majority of the sunlight hitting it. At the same time, white boats are spotted more easily than those of other colors. White boats also show less damage caused by slaine conditions. Why Are Boats White? Computer: SUMMARIZE(1) > Summary The webpage lists five primary reasons that boats are often white:

1. White reflects sunlight, keeping the boat interior cooler.

2. Damage, rust, and algae are easier to spot on a white hull.

3. White reduces manufacturing costs and time because it is a standard color for manufacturers.

4. White is highly visible, making it easier to spot the boat from a distance.

5. Imperfections, scratches, and fading are less noticeable on a white boat. Computer: ANSWER("Boats are often white because it keeps them cool, makes them more visible, and makes it easier to spot damage.")

Q: Why are almost all boats pink? Computer: SEARCH("why are boats pink")

> Search Results [1] Pink Staining | What Is It & How Do I Prevent It? - Sailrite

## Links

- Previous part: [5.1.1 Using multiple tools to solve more complex tasks (part 2)](/papers/sparks-of-agi/5-1-1-using-multiple-tools-to-solve-more-complex-tasks-part-2.md)
- Continues in: [5.1.1 Using multiple tools to solve more complex tasks (part 4)](/papers/sparks-of-agi/5-1-1-using-multiple-tools-to-solve-more-complex-tasks-part-4.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

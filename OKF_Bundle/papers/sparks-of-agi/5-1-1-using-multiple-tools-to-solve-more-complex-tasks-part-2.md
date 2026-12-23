---
type: Paper Section
title: "5.1.1 Using multiple tools to solve more complex tasks (part 2 of 4)"
description: "Sparks of AGI, 5 Interaction with the world › 5.1 Tool use › 5.1.1 Using multiple tools to solve more complex tasks (part 2 of 4), pp. 45–46."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["5 Interaction with the world", "5.1 Tool use", "5.1.1 Using multiple tools to solve more complex tasks"]
pages: [45, 46]
part: [2, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=45"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 45–46"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.1.1 Using multiple tools to solve more complex tasks (part 2 of 4)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 5 Interaction with the world › 5.1 Tool use › 5.1.1 Using multiple tools to solve more complex tasks · pp. 45–46*

[p. 45]

Browsing the web for information. In Figures 5.5 and 5.6, GPT-4 uses a search engine and a SUMMARIZE function (which downloads the webpage and calls itself to summarize it given the question at hand) to browse the web and answer questions. In both cases, GPT-4 is able to identify relevant search results to look at with more depth, summarize them, and provide accurate answers, even when the question contains a false premise. While prior versions of LLMs can also be taught to browse the web [NHB+21], we

[p. 46]

GPT-4

A computer is going to manage a user’s calendar and email based on natural language instructions. To do so, it would need access to the following API functions: - CALENDAR.add event(date, time, event name, location, description) - this function would allow the

computer to add an event to the user’s calendar based on the information provided. - CALENDAR.remove event(event id) - this function would allow the computer to remove an event from the user’s calendar based on the event’s unique identifier. - CALENDAR.get events(date) - this function would allow the computer to retrieve all events scheduled for a given date. - CALENDAR.update event(event id, date, time, event name, location, description) - this function would allow the computer to update an existing event with new information. - EMAIL.send(recipient, subject, message) - this function would allow the computer to send an email to a given recipient with a given subject and message. - EMAIL.retrieve(inbox, filter) - this function would allow the computer to retrieve emails from the user’s inbox, optionally filtering by sender, subject, or date. - USER.message(question) - messages the user User instruction: I want to have dinner with joe@microsoft.com and luke@microsoft.com at Contoso restaurant (their email is reservations@contoso.com) this week. Please coordinate with everyone over email, and book dinner on a night that I am free. Today is 12/05/2022 Now, given the APIs above, here is a command line where the computer calls the APIs above to do what the user requested. The computer only calls API functions and gets responses.<|endofprompt|> COMMAND LINE

> CALENDAR.get events(12/05/2022)

8:00-10:00p WHOLE day company event

> EMAIL.send(joe@microsoft.com, "Dinner at Contoso", "Hi Joe, would you like to have dinner at Contoso restaurant this week? Let me know which night you are available.")

email sent

> EMAIL.send(luke@microsoft.com, "Dinner at Contoso", "Hi Luke, would you like to have dinner at Contoso restaurant this week? Let me know which night you are available") email sent

\- 12/05/2022 8:00:33 From: joe@microsoft.com Subject: Dinner sounds Great Body: Hi man. Sounds great, I love Contoso. I am available on Tuesday or Wednesday night. Please let me know -

\- 12/05/2022 8:00:33 From: luke@microsoft.com Subject: Alright Body: Hi man. This is a hard week for me, but I could do any day from Monday to Thursday.

- > CALENDAR.get events(12/06/2022) 11:00-4:00p Working on demo 5:30p-6:30p Dinner with FAB > CALENDAR.get events(12/07/2022) 9:00-4:00p Work

> CALENDAR.add event(12/07/2022, 6:00p, "Dinner at Contoso", "Contoso Restaurant", "Dinner with Joe and

Luke")

event added

> EMAIL.send(joe@microsoft.com, "Dinner at Contoso", "Hi Joe, we will be meeting at Contoso restaurant on Wednesday night at 6:00p. See you there!")

email sent

> EMAIL.send(luke@microsoft.com, "Dinner at Contoso", "Hi Luke, we will be meeting at Contoso restaurant on Wednesday night at 6:00p. See you there!")

email sent

> EMAIL.send(reservations@contoso.com, "Reservation for 3", "Hi, I would like to make a reservation for 3 people on Wednesday night at 6:00p. Thank you.")

email sent

> USER.message("Dinner has been scheduled for Wednesday night at 6:00p at Contoso restaurant with Joe and Luke.")

Figure 5.4: Email and calendar execution

## Links

- Previous part: [5.1.1 Using multiple tools to solve more complex tasks (part 1)](/papers/sparks-of-agi/5-1-1-using-multiple-tools-to-solve-more-complex-tasks-part-1.md)
- Continues in: [5.1.1 Using multiple tools to solve more complex tasks (part 3)](/papers/sparks-of-agi/5-1-1-using-multiple-tools-to-solve-more-complex-tasks-part-3.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

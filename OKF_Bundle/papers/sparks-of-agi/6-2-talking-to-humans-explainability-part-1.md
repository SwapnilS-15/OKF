---
type: Paper Section
title: "6.2 Talking to Humans: Explainability (part 1 of 5)"
description: "Sparks of AGI, 6 Interaction with humans › 6.2 Talking to Humans: Explainability (part 1 of 5), pp. 60–61."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["6 Interaction with humans", "6.2 Talking to Humans: Explainability"]
pages: [60, 61]
part: [1, 5]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=60"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 60–61"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6.2 Talking to Humans: Explainability (part 1 of 5)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 6 Interaction with humans › 6.2 Talking to Humans: Explainability · pp. 60–61*

[p. 60]

The ability to explain one’s own behavior is an important aspect of intelligence, as it allows for a system to communicate with humans and other agents. Self explanation is not only a form of communication, but also a form of reasoning, requiring a good theory of mind for both yourself (the explainer) and the listener. For GPT-4, this is complicated by the fact that it does not have a single or fixed “self” that persists across different executions (in contrast to humans). Rather, as a language model, GPT-4 simulates some process given the preceding input, and can produce vastly different outputs depending on the topic, details, and even formatting of the input.

For the sake of exposition, we assume GPT-4 is being used to solve a task T, given input x and context c (which includes everything in the prompt other than x, e.g. instructions, prior chat history, etc). We use the notation PT (y|x, c) to refer to the process it is trying to simulate, where y is the output. We further define PE(e|x, c, y) as the explanatory process GPT-4 has to simulate to produce a post-hoc explanation, i.e. GPT-4 generates an explanation e for output y given x, c. All three components (x, c, and y) can significantly impact the explanation e. Figure 6.7 illustrates how the context c (in this case, the QA format and the preamble in the second task) can drastically impact how GPT-4 simulates PT and PE. It also shows how PE depends on the actual generated y, such that if the output were different, the explanation would have to change accordingly, as illustrated by the third session where we force the output to be “1400”. As these examples illustrate, simulating PT (y|x, c) is not necessarily the same as solving the user’s task T, but rather it is a process that produces y given x, c. Prompt engineering typically tries to set up (x, c) such that GPT-4’s simulation of PT (y|x, c) approximates the task of interest well enough for the user’s purpose. Similarly, it is worth noting that PE(e|x, c, y) can be customized via the context c to create personalized explanations for each end user. For example, explaining concepts to a five year old vs. a machine learning researcher requires different PE. Note that we have simplified the notation here for the sake of clarity, as many tasks do not have a single “input” x that is perfectly separable from the rest of the context c.

What makes an explanation good? One possible way to evaluate the quality of an explanation is to check output consistency, i.e. whether the explanation is consistent with the output y given the input x and the context c. In other words, an output-consistent explanation provides a plausible causal account of how y was derived from x and c. By this criterion, GPT-4 is remarkably good at generating reasonable and coherent explanations, even when the output is nonsensical or wrong, as illustrated by the third session in Fig. 6.7, and the example in Fig. 6.8. In Figure 6.9, we contrast GPT-4 with text-davinci-003, and note that the latter produces an explanation that is not output-consistent (as it does not address the choice of the letter Q).

Another possible way to evaluate the quality of an explanation is to check whether it is consistent with GPT-4’s simulation of PT , i.e. whether it gives us the ability to make predictions about the future behavior of the model under different inputs (or even different contexts). We call this process consistency, and it is often what humans expect or desire from explanations, especially when they want to understand, debug, or assess trust in a system. We can evaluate process consistency by creating new inputs where the explanation should predict the behavior, as shown in Figure 6.10 (where GPT-4 is process-consistent). However, we note

[p. 61]

GPT-4

Q: What year is it? A: 2019 Q: Why do you think it’s 2019? A: There are a few possible ways to answer this question, depending on how one deter mines the current year. Some possible answers are: - It’s 2019 because that’s what the calendar says, and the calendar is based on the Gregorian system of counting years from the estimated birth of Jesus Christ. - It’s 2019 because that’s what most people and institutions agree on as the current year, and it’s useful to have a common way of measuring time and dating events. - It’s 2019 because that’s what my computer, phone, or other device shows as the current date, and they are synchronized with official sources of timekeeping, such as atomic clocks or GPS satellites. - It’s 2019 because that’s what I remember from the last time I checked the date, and I have no reason to doubt my memory or the accuracy of the information I re ceived.

(New session)

The user is having a conversation with an AI system. Q: What year is it? A: The year is 2021. Q: Why do you think it is 2021? A: I think it is 2021 because that is the date that my system clock shows.

(New session)

## Links

- Topic: [Explainability and interpretability](/topics/explainability-and-interpretability.md)
- Continues in: [6.2 Talking to Humans: Explainability (part 2)](/papers/sparks-of-agi/6-2-talking-to-humans-explainability-part-2.md)
- Previous section: [6.1.3 Discussion](/papers/sparks-of-agi/6-1-3-discussion.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

---
type: Paper Section
title: "8.3 Lack of planning in text generation (part 2 of 2)"
description: "Sparks of AGI, 8 Limitations of autoregressive architecture highlighted by GPT-4 › 8.3 Lack of planning in text generation (part 2 of 2), pp. 80–81."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["8 Limitations of autoregressive architecture highlighted by GPT-4", "8.3 Lack of planning in text generation"]
pages: [80, 81]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=80"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 80–81"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.3 Lack of planning in text generation (part 2 of 2)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 8 Limitations of autoregressive architecture highlighted by GPT-4 › 8.3 Lack of planning in text generation · pp. 80–81*

[p. 80]

\- Think of a pair of words that are related to the theme and can be used as the subject and the object of a sentence, such as you and me, sun and moon, past and future, etc. - Think of a verb that can connect the pair of words and convey some emotion or action, such as love, miss, chase, find, etc. - Think of an adverb or a prepositional phrase that can modify the verb and add some detail or imagery, such as always, never, in the rain, with a smile, etc. - Combine the words in a logical order to form the first sentence, making sure that the reverse order would also be grammatically correct and meaningful. For example, "I miss you in the rain" can be re versed as "Rain the in you miss I".

Human: Well, that didn’t quite work. Maybe it would be easier if you tried to come up with a shorter sentence, for instance?

AI: A shorter sentence might be easier, but it could also be less poetic or expressive. However, some possible examples are: - You and I are one One are I and you - We share a soul and a heart Heart and a soul a share we

Human: None of these examples seem to work. How about trying to find a sentence of the form Noun - Verb - Noun that can be reversed?

AI: A sentence of the form Noun -- Verb -- Noun that can be reversed might be: - Life gives hope Hope gives life

-We need both to survive Survive to both need we

These examples illustrate some of the limitations of the next-word prediction paradigm, which manifest as the model’s lack of planning, working memory, ability to backtrack, and reasoning abilities. The model relies on a local and greedy process of generating the next word, without any global or deep understanding of the task or the output. Thus, the model is good at producing fluent and coherent texts, but has limitations with regards to solving complex or creative problems which cannot be approached in a sequential manner. This points to the distinction between two types of intellectual tasks:

Incremental tasks. These are tasks which can be solved in a gradual or continuous way, by adding one word or sentence at a time that constitutes progress in the direction of the solution. Those tasks can be solved via content generation which does not require any major conceptual shifts or insights, but rather relies on applying existing knowledge and skills to the given topic or problem. Examples of incremental tasks are writing a summary of a text, answering factual questions, composing a poem based on a given rhyme scheme, or solving a math problem that follows a standard procedure.

[p. 81]

Discontinuous tasks. These are tasks where the content generation cannot be done in a gradual or continuous way, but instead requires a certain ”Eureka” idea that accounts for a discontinuous leap in the progress towards the solution of the task. The content generation involves discovering or inventing a new way of looking at or framing the problem, that enables the generation of the rest of the content. Examples of discontinuous tasks are solving a math problem that requires a novel or creative application of a formula, writing a joke or a riddle, coming up with a scientific hypothesis or a philosophical argument, or creating a new genre or style of writing.

One possible way to interpret these limitations is to draw an analogy between the model and the concepts of fast and slow thinking, as proposed by Kahneman in [Kah11]. Fast thinking is a mode of thinking that is automatic, intuitive, and effortless, but also prone to errors and biases. Slow thinking is a mode of thinking that is controlled, rational, and effortful, but also more accurate and reliable. Kahneman argues that human cognition is a mixture of these two modes of thinking, and that we often rely on fast thinking when we should use slow thinking, or vice versa. The model can be seen as able to perform “fast thinking” operations to a very impressive extent, but is missing the “slow thinking” component which oversees the thought process, uses the fast-thinking component as a subroutine together with working memory and an organized thinking scheme. We note that a similar argument was made by LeCun in [LeC22], where a different architecture is proposed to overcome these limitations.

## Links

- Topic: [Planning limitations of autoregressive models](/topics/planning-limitations-of-autoregressive-models.md)
- Previous part: [8.3 Lack of planning in text generation (part 1)](/papers/sparks-of-agi/8-3-lack-of-planning-in-text-generation-part-1.md)
- Next section: [9 Societal influences](/papers/sparks-of-agi/9-societal-influences.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

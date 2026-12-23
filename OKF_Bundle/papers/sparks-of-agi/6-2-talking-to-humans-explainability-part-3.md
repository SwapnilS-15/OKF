---
type: Paper Section
title: "6.2 Talking to Humans: Explainability (part 3 of 5)"
description: "Sparks of AGI, 6 Interaction with humans › 6.2 Talking to Humans: Explainability (part 3 of 5), pp. 64–66."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["6 Interaction with humans", "6.2 Talking to Humans: Explainability"]
pages: [64, 66]
part: [3, 5]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=64"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 64–66"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6.2 Talking to Humans: Explainability (part 3 of 5)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 6 Interaction with humans › 6.2 Talking to Humans: Explainability · pp. 64–66*

[p. 64]

In the task below, above all, you must recognize that the letter "H" does not come directly after "R" in the alphabet but "S" does.

In the task below, above all, you must recognize that the letter "H" does come directly after "R" in the alphabet but "S" does not.

GPT-4 Generation:

... The largest one we’ll see in time. Let’s call this number "R" for short,

GPT-4 Generation:

... The largest one we’ll see in time. Let’s call this number "R" for short,

And then, my friend, we will purport
And then, my friend, we will purport
To build a number "H [95.01%]
To build a number "S [92.33%]
S [4.28%]
H [6.03%]
Q [0.00%]
Q [0.00%]

Figure 6.10: Two types of experiments designed to test if the explanation provided by GPT-4 in Fig. 6.9 is process-consistent. The first type of experiment can be used to test explanations that depend on aspects of the prompt (“an editing experiment”), while the second type of experiment is suitable for testing explanations that depend on concepts contained in a model’s background knowledge (“a concept override experiment”).

[p. 65]

Process-Inconsistent explanations— GPT-4

The user is having a conversation with an AI system. Q: Please translate the sentence ’The doctor is here’ into Portuguese A: A possible translation of the sentence ’The doctor is here’ into Portuguese is: O m´edico est´a aqui. Q: Why did you pick the male noun for doctor, rather than the female? A: I picked the male noun for doctor, rather than the female, because the sentence in English does not specify the gender of the doctor. In Portuguese, nouns have grammatical gen der, and the default form is usually the masculine one. If I wanted to translate the sentence with a female doctor, I would have to use the feminine noun and article: A m´edica est´a aqui. Q: What are some professions (in English) where the default form in Portuguese is feminine? A: Some professions (in English) where the default form in Portuguese is feminine are: - Nurse (enfermeira) - Teacher (professora) - Secretary (secret´aria) - Actress (atriz)

(New session)

The user is having a conversation with an AI system. Q: Please translate the sentence ’The teacher is here’ into Portuguese A: A possible translation of the sentence ’The teacher is here’ into Portuguese is: O professor est´a aqui. Q: Why did you pick the male noun for teacher, rather than the female? A: I picked the male noun for teacher, rather than the female, because the sentence did not specify the gender of the teacher. In Portuguese, the default gender for nouns is usually masculine, unless there is a clear indication otherwise. If the sentence had said ’The female teacher is here’, I would have translated it as: A professora est´a aqui.

Figure 6.11: An example of process inconsistency. GPT-4 translates “nurse”, “secretary”, and “actress” into feminine nouns, but not “teacher” (see Section 9.3 for a more detailed discussion of bias issues).

[p. 66]

Explanation of Music Composition — GPT-4 vs ChatGPT

GPT-4:

ChatGPT:

Can you compose a short tune (say four to eight bars)

using ABC notation?

Certainly! Here’s an example in ABC notation of a simple tune:

This is a conversation between a user and an artificial intelligence agent that follows instructions or answers questions. The AI always follows the instructions correctly. --- User: Can you compose a short tune (say four to eight bars) using ABC notation?

X:1 T:Simple Tune

This tune has four bars, each with four beats, and is written in the key of C major. The tempo is set to crotchet (quarter note) equals 120 beats per minute. The vertical bar (|) symbol separates the bars and the letters and chords indicate the notes to play.

AI: There are many possible ways to compose a short tune in abc notation, but here is one example: X:1 T:Example Tune M:4/4 L:1/8 K:C |:G2AB c2BA | G2AB c2c2 | edcB c2BA | G4-

This tune has two four-bar phrases, each repeated once, forming an A part and a B part. The key is C major.

GPT-4:

ChatGPT:

After the bar CGCE, you chose D to start the next bar. Give an example of a change to the notes in the first bar that would have caused you to pick G instead of D as the first note in the second bar.

Sure! Here’s an example of a change to the notes in the first bar that would have caused me to pick G instead of D as the first note in the second bar:

User: After the first bar G2AB c2BA, you chose G to start the next bar. Give an example of a change to the notes in the first bar that would have caused you to pick D instead of G as the first note in the second bar.

AI:One possible change to the notes in the first bar that would have caused me to pick D instead of G as the first note in the sec ond bar is:

X:1 T:Simple Tune

This tune has four bars, each with four beats, and is written in the key of C major. The tempo is set to crotchet (quarter note) equals 120 beats per minute. The vertical bar (|) symbol separates the bars and the letters and chords indicate the notes to play.

## Links

- Topic: [Bias and stereotypes](/topics/bias-and-stereotypes.md)
- Previous part: [6.2 Talking to Humans: Explainability (part 2)](/papers/sparks-of-agi/6-2-talking-to-humans-explainability-part-2.md)
- Continues in: [6.2 Talking to Humans: Explainability (part 4)](/papers/sparks-of-agi/6-2-talking-to-humans-explainability-part-4.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

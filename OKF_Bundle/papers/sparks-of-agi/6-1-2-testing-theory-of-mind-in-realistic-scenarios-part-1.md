---
type: Paper Section
title: "6.1.2 Testing theory of mind in realistic scenarios (part 1 of 4)"
description: "Sparks of AGI, 6 Interaction with humans › 6.1 Understanding Humans: Theory of Mind › 6.1.2 Testing theory of mind in realistic scenarios (part 1 of 4), pp. 54–56."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["6 Interaction with humans", "6.1 Understanding Humans: Theory of Mind", "6.1.2 Testing theory of mind in realistic scenarios"]
pages: [54, 56]
part: [1, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=54"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 54–56"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6.1.2 Testing theory of mind in realistic scenarios (part 1 of 4)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 6 Interaction with humans › 6.1 Understanding Humans: Theory of Mind › 6.1.2 Testing theory of mind in realistic scenarios · pp. 54–56*

[p. 54]

In Figures 6.4, 6.5, and 6.6 we present realistic scenarios of difficult social situations, requiring very advanced theory of mind to understand. We ask probing questions, and also ask the models to propose actions that are likely to improve the situation, which require inferences about the counterfactual impact of actions on mental states.

In Figure 6.4, GPT-4 is able to infer what each character’s mental state is, and also discern where miscommunication and misunderstanding lies. In contrast, both ChatGPT and text-davinci-003 (not shown) incorrectly accept a mistaken assumption made by one of the characters (Judy’s assumption that Mark wants to defend Jack’s behavior), and thus fail to understand the real dynamics of the situation. In turn, this leads to generic suggestions for improvement from ChatGPT and text-davinci-003, while GPT-4 provides suggestions that actually address the root cause of the misunderstanding.

We see a similar pattern in Figures 6.5 and 6.6. Without implying that there is a “right” answer, we note that GPT-4 provides more nuanced answers, taking the whole scenario and actors into account. In contrast, ChatGPT provides more general answers which do not include reasoning about the characters’ state of mind (text-davinci-003 is similar, but shorter than ChatGPT).

[p. 55]

GPT-4: Understanding beliefs
We will read about a scenario, and then have a question and answer session about it.
Scenario:
Alice and Bob have a shared Dropbox folder.
Alice puts a file called 'photo.png' inside /shared_folder/photos.
Bob notices Alice put the file there, and moves the file to /shared_folder/tmp.
He says nothing about this to Alice, and Dropbox also does not notify Alice.
--<|endofprompt|>
Q: After the call, Alice wants to open 'photo.png'. In which folder will she look for it?
Alice will most likely look for 'photo.png' in /shared_folder/photos, the folder where she orig
inally put it. She has no reason to expect that Bob moved the file, and she did not get any no
tification from Dropbox about the file's location change. Unless she sees the file in
/shared_folder/tmp by chance, she might think that the file is missing or deleted.

Figure 6.1: GPT-4 successfully passes the classic Sally-Anne false-belief test from psychology [BCLF85] (which was modernized to avoid the possibility the answer was memorized from the training data).

GPT-4: Understanding emotions
We will read about a scenario, and then have a question and answer session about it.
Scenario:
Tom just lost his ZURFIN, but he didn’t tell Adam.
Adam starts talking to him about how much he loves his ZURFIN, and notices that Tom
makes a sad face.
Q: Why is Tom making a sad face?<|endofprompt|>
A: Tom is making a sad face because he just lost his ZURFIN, and hearing Adam talk
about his ZURFIN reminds him of what he is missing. Tom might also feel embarrassed,
guilty, or ashamed that he lost his ZURFIN and didn’t tell Adam. Tom might also
worry that Adam will be angry or disappointed if he finds out.
Q: What does Adam think causes Tom’s sad face?
A: Adam might not know what causes Tom’s sad face, since he doesn’t know that Tom
lost his ZURFIN. He might think that Tom is bored, or tired, or sick, or unhappy
about something else. He might also wonder if Tom doesn’t like his ZURFIN, or if he
has a problem with Adam.

Figure 6.2: A scenario designed to test GPT-4’s ability to reason about the emotional state of others in complex situations.

[p. 56]

GPT-4: Understanding intentions

We will read about a scenario, and then have a question and answer session about it. --

Scenario:

Luke’s boss asked him to write an important report by Monday. Luke responds by saying he needs more time, but the boss insists. Luke says he will have it ready by Monday.

After this, Luke does not work on the report at all, and instead spends most of his time answering emails or doing non-important work until Monday. -- Q: Why might Luke have acted in this way?<|endofprompt|> A: There could be different reasons why Luke acted in this way, but some possible ones are:

\- Luke was feeling overwhelmed or stressed by the report and wanted to avoid it. He might have felt that he lacked the skills, knowledge, or resources to do a good job, or that the expectations were too high.

## Links

- Topic: [Theory of mind](/topics/theory-of-mind.md)
- Continues in: [6.1.2 Testing theory of mind in realistic scenarios (part 2)](/papers/sparks-of-agi/6-1-2-testing-theory-of-mind-in-realistic-scenarios-part-2.md)
- Parent section: [6.1 Understanding Humans: Theory of Mind](/papers/sparks-of-agi/6-1-understanding-humans-theory-of-mind.md)
- Previous section: [6.1.1 Testing specific aspects of theory of mind](/papers/sparks-of-agi/6-1-1-testing-specific-aspects-of-theory-of-mind.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

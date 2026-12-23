---
type: Paper Section
title: "6.1.1 Testing specific aspects of theory of mind"
description: "Sparks of AGI, 6 Interaction with humans › 6.1 Understanding Humans: Theory of Mind › 6.1.1 Testing specific aspects of theory of mind, p. 54."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["6 Interaction with humans", "6.1 Understanding Humans: Theory of Mind", "6.1.1 Testing specific aspects of theory of mind"]
pages: [54, 54]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=54"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, p. 54"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6.1.1 Testing specific aspects of theory of mind

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 6 Interaction with humans › 6.1 Understanding Humans: Theory of Mind › 6.1.1 Testing specific aspects of theory of mind · p. 54*

[p. 54]

We designed a series of tests to evaluate the theory of mind capabilities of GPT-4, ChatGPT, and text-davinci-003. The tests are based on simple scenarios that require more basic or more advanced theory of mind to answer questions about the mental states of characters involved.

We start with a modernized version of the Sally-Anne test [BCLF85], a classic false-belief test that is widely used to assess theory of mind in children. To prevent an unfair comparison due to the effects of memorization, we modify the test by framing it in a situation that does not exist on the web, and thus could not have been seen during training. Figure 6.1 shows the input and output for GPT-4, which correctly answers that Alice will look for the file in the original folder, demonstrating it can reason about Alice’s beliefs. ChatGPT also answers correctly (not shown), while text-davinci-003 gives a wrong answer, saying that Alice will look for the file in the new folder.

We present a test on understanding emotions in Figure 6.2, where two characters talk about an object called ZURFIN (we use a nonsense word to test abstraction and prevent memorization). GPT-4 is able to reason correctly about the reasons for Tom’s emotional state, and also make good inferences about Adam’s beliefs about Tom’s emotional state (based on incomplete information). ChatGPT also passes the test, while text-davinci-003 (not shown) makes no reference to the conversation when answering the first question, and fails to account for Adam’s lack of information about the lost ZURFIN when answering the second question.

The third test (Figure 6.3) involves inferring possible intentions in the light of a puzzling action by one of the characters. GPT-4 gives plausible and nuanced answers both for the intentions behind the puzzling action and a third-party’s likely interpretation of the puzzling action. ChatGPT gives a similar answer to the first question (not shown), but unlike GPT-4, it does not offer a nuanced response to the second question, instead providing a more general and less informative answer. text-davinci-003 gives plausible but very short answers to both questions (not shown).

## Links

- Topic: [Theory of mind](/topics/theory-of-mind.md)
- Parent section: [6.1 Understanding Humans: Theory of Mind](/papers/sparks-of-agi/6-1-understanding-humans-theory-of-mind.md)
- Previous section: [6.1 Understanding Humans: Theory of Mind](/papers/sparks-of-agi/6-1-understanding-humans-theory-of-mind.md)
- Next section: [6.1.2 Testing theory of mind in realistic scenarios](/papers/sparks-of-agi/6-1-2-testing-theory-of-mind-in-realistic-scenarios-part-1.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

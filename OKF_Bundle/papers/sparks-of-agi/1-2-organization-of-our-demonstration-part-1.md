---
type: Paper Section
title: "1.2 Organization of our demonstration (part 1 of 4)"
description: "Sparks of AGI, 1 Introduction › 1.2 Organization of our demonstration (part 1 of 4), pp. 8–9."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["1 Introduction", "1.2 Organization of our demonstration"]
pages: [8, 9]
part: [1, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=8"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 8–9"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 1.2 Organization of our demonstration (part 1 of 4)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 1 Introduction › 1.2 Organization of our demonstration · pp. 8–9*

[p. 8]

We execute the approach outlined above on a few selected topics to explore the reasoning, planning, and learning aptitudes of GPT-4.

1. GPT-4’s primary strength is its unparalleled mastery of natural language. It can not only generate fluent and coherent text, but also understand and manipulate it in various ways, such as summarizing, translating, or answering an extremely broad set of questions. Moreover, by translating we mean not only between different natural languages but also translations in tone and style, as well as across domains such as medicine, law, accounting, computer programming, music, and more, see the Plato dialogue in Figure 1.6. These skills clearly demonstrate that GPT-4 can manipulate complex concepts, which is a core aspect of reasoning. We explore further GPT-4’s combination skills across modalities and disciplines in Section 2. We also give some more experiments on language in Section 7.

2. Coding and mathematics are emblematic of the ability to reason. We explore GPT-4’s abilities in these domains respectively in Section 3 and Section 4. We note however that, just like in all the other parts of the paper, we only scratch the surface of those topics and that entire papers can be (and will be) written about GPT-4’s performance in these domains. Moreover, we could have chosen several other expert domains to showcase GPT-4’s general reasoning capabilities such as medicine or law. We ran

[p. 9]

Figure 1.5: GPT-4 passes mock technical interviews on LeetCode. GPT-4 could potentially be hired as a software engineer.

preliminary tests (see [Ope23] for much more) on the multiple choice component (majority of the score) of the US Medical Licensing Exam Step 1, 2, and 3 with an accuracy around 80% in each. A similar preliminary test of GPT-4’s competency on the Multistate Bar Exam showed an accuracy above 70%.

We note that the emergence of human-level abilities in these domains has recently been observed with the latest generation of LLMs, e.g., see [LAD+22, SAT+22] for Google’s PaLM on respectively mathematics and medicine, and [BIK22] for GPT-3.5 on in law. Our approach to study GPT-4 is different from these works, as we explained previously.

3. In Section 5, we test the model’s ability to plan as well as to some extent to learn from experience by having it play various games (or, flipping the table, simulate a game environment), as well as interact with tools. In particular, the fact that GPT-4 can use tools (including itself) will certainly be of immense importance to build real-world applications with GPT-4.

4. An important part of our argumentation is that GPT-4 attains human-level performance on many tasks. As such, it is natural to ask how well GPT-4 understands humans themselves. We show several experiments on this question in Section 6, both in terms of understanding humans as well as GPT-4 making itself understandable to humans, i.e., addressing the problem of explainability. We note in particular that such tasks require a great deal of common sense, which so far has been a well-known pain point for LLMs [DM15]. In Figure 1.7, we give a first example of how much better GPT-4 is at commonsense questions compared to ChatGPT, and provide some further examples in Appendix A.

5. Throughout the paper we emphasize limitations whenever we found one, but we also dedicate Section 8 to an in-depth analysis of the lack of planning, likely a direct consequence of the autoregressive nature of GPT-4’s architecture.

6. Finally in Section 9, we discuss the expected societal impact of this early form of AGI, and in Section 10, we share key challenges, directions, and next steps for the field.

A question that might be lingering on many readers’ mind is whether GPT-4 truly understands all these concepts, or whether it just became much better than previous models at improvising on the fly, without any real or deep understanding. We hope that after reading this paper the question should almost flip, and that one might be left wondering how much more there is to true understanding than on-the-fly improvisation. Can one reasonably say that a system that passes exams for software engineering candidates (Figure 1.5) is not really intelligent? Perhaps the only real test of understanding is whether one can produce new knowledge, such as proving new mathematical theorems, a feat that currently remains out of reach for LLMs.

## Links

- Topic: [PaLM](/topics/palm.md)
- Topic: [Theory of mind](/topics/theory-of-mind.md)
- Continues in: [1.2 Organization of our demonstration (part 2)](/papers/sparks-of-agi/1-2-organization-of-our-demonstration-part-2.md)
- Parent section: [1 Introduction](/papers/sparks-of-agi/1-introduction-part-1.md)
- Previous section: [1.1 Our approach to studying GPT-4’s intelligence](/papers/sparks-of-agi/1-1-our-approach-to-studying-gpt-4s-intelligence-part-2.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

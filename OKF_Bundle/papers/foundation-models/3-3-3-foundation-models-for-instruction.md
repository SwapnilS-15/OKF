---
type: Paper Section
title: "3.3.3 Foundation models for instruction."
description: "Foundation Models report, 3 APPLICATIONS › 3.3 Education › 3.3.3 Foundation models for instruction., pp. 71–72."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["3 APPLICATIONS", "3.3 Education", "3.3.3 Foundation models for instruction."]
pages: [71, 72]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=71"
    title: "On the Opportunities and Risks of Foundation Models, pp. 71–72"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.3.3 Foundation models for instruction.

*On the Opportunities and Risks of Foundation Models › 3 APPLICATIONS › 3.3 Education › 3.3.3 Foundation models for instruction. · pp. 71–72*

[p. 71]

Reasoning about student understanding is an essential step towards a second objective: provide inclusive, high quality instruction. Computational approaches to instruction focus on different tasks like content personalization [Connor 2019], question generation [Guo et al. 2016; Willis et al. 2019; Srivastava and Goodman 2021], adaptive curriculum design [Mandel et al. 2014; Doroudi et al. 2017], and predicting instructor intervention [Chandrasekaran and Kan 2019; Alrajhi et al. 2021]. In this subsection, we discuss how foundation models could be useful in the act of teaching students.

Since effective teaching requires reasoning about student understanding, the previous discussions on understanding subject matter and “noticing” are extremely relevant. However, providing effective instruction requires an additional capability: that of understanding **pedagogy** [McKenzie 2003]. This encapsulates an effective understanding of techniques to guide a student, such as asking Socratic questions or providing analogies/contrasting cases; using encouraging or supportive language; tailoring the difficulty of questions to the student; and generating examples that are relevant to a student’s interests and background.

How can foundation models be adapted to understand good pedagogy for instruction? One idea is to consider adaptation using data source where instruction is the primary role. For example, data from question answering forums like StackOverflow could potentially be used to build a tutor which can parrot common Socratic questions. Similarly, a foundation model adapted on encyclopedias such as Wikipedia might be able to give answers to student questions which are (often) factually correct. There are also public data sources like textbooks, lecture videos, lesson plans, and graded feedback that collectively contain important pedagogical behaviours which could be adapted by foundation models (Figure 15).

Another adaptation challenge for instruction based on foundation model is to learn how to speak to students like teachers. The language used by teachers is often different from the language used by the general population. Teachers are ideally trained to speak to students with respect and in a way that intentionally helps them form a positive identity with the subject being learned [Truax 2018]. Cautionary examples like Microsoft’s 2016 Twitter bot “Tay," a chatbot that started generating hate speech within 24 hours of being deployed live, show us the importance of explicitly accounting for this factor in education. To train a language model which is more heavily influenced by professional teachers in classrooms, we could perhaps adapt foundation models to data sources like lecture videos or recorded office hour videos.

The adaptation problem above is compounded by the fact that different education contexts vary significantly in the kind of language that would be appropriate: for example, effective instruction in a 5th-grade science class would look quite different from that in a college physics class, much less a college literature class. This presents technical challenges beyond what would be faced in typical NLP domain shift settings (e.g., question answering based on news articles vs. Reddit posts), as the foundation model would need to be fluidly adaptable in terms of its tone and language, and not just the factual content that it generates.

[p. 72]

Beyond sound pedagogical techniques and instructional language, how might foundation models provide even more insightful forms of instruction? §2.1: language of this paper highlights the fact that remarkably complex language can be acquired by babies in a short amount of time. As the authors point out, a salient difference between foundation model training and human language acquisition is that “human language is grounded to the real world: for example, a baby’s caretakers point to objects while they talk about them." This same insight can also inspire ideas as to how foundation models can be used for generative education. Humans seem to learn well when presented with real-world analogies and contrasts which may be cross-cutting between their current context and past experiences. For example, when teaching sign language, an instructor might use an analogy such as "the hand shapes for the word ‘morning’ looks like the sun rising" or note that “the hand shape you just made look very similar to another word, so let us focus on the differences." As another example, when teaching Swahili to a learner who already knows Arabic and English, an instructor could point out that the Swahili word for 8 (pronounced nane) is a “false friend” that is phonetically similar to English word for 9 (pronounced nine). Foundation models that can integrate multi-modal data have the potential to make these kinds of rich analogies and comparisons that are typical in childhood language learning (Figure 16).

## Links

- Parent section: [3.3 Education](/papers/foundation-models/3-3-education-part-1.md)
- Previous section: [3.3.2 Foundation models of student thought.](/papers/foundation-models/3-3-2-foundation-models-of-student-thought-part-2.md)
- Next section: [4 TECHNOLOGY](/papers/foundation-models/4-technology.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)

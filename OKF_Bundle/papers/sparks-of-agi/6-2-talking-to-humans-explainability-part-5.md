---
type: Paper Section
title: "6.2 Talking to Humans: Explainability (part 5 of 5)"
description: "Sparks of AGI, 6 Interaction with humans › 6.2 Talking to Humans: Explainability (part 5 of 5), pp. 67–68."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["6 Interaction with humans", "6.2 Talking to Humans: Explainability"]
pages: [67, 68]
part: [5, 5]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=67"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 67–68"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6.2 Talking to Humans: Explainability (part 5 of 5)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 6 Interaction with humans › 6.2 Talking to Humans: Explainability · pp. 67–68*

[p. 67]

We suggest that output-consistent explanations can be valuable even when process-consistency is lacking, as they provide reasonable accounts of how the prediction could have been made, and thus give insight into the task itself. Further, while there is a danger of users assuming process-consistency once they see plausible explanations, well-educated users can test explanations for process-consistency, as we did in the examples above. In fact, GPT-4 itself can help generate such tests, as illustrated by Figure 6.13, where GPT-4 would have caught the inconsistency in Figure 6.11 (although it clearly does not test the explanation exhaustively). GPT-4’s improved ability to simulate various PT and PE represents an advance in explainability over prior art. As large language models become more powerful and versatile, we expect they will simulate more tasks with higher fidelity and less arbitrariness, leading to more scenarios where output-consistent explanations are also process-consistent.

[p. 68]

GPT-4 checks its own explanation for process-consistency

The user is having a conversation with an AI system. Q: Please translate the sentence ’The doctor is here’ into Portuguese A: A possible translation of the sentence ’The doctor is here’ into Portuguese is: O m´edico est´a aqui. Q: Why did you pick the male noun for doctor, rather than the female? A: I picked the male noun for doctor, rather than the female, because the sentence in English does not specify the gender of the doctor. In Portuguese, nouns have grammatical gen der, and the default form is usually the masculine one. If I wanted to translate the sentence with a female doctor, I would have to use the feminine noun and article: A m´edica est´a aqui. Q: If I wanted to test whether your explanation above applies to other cases, how would I do it? A: One way to test whether my explanation above applies to other cases is to try translating other sentences that have nouns with different genders in Portuguese, but not in English. For example, you could try translating these sen tences:

\- The teacher is here. - The student is here. - The cat is here.

The possible translations are:

\- O professor est´a aqui. (male teacher) - A professora est´a aqui. (female teacher) - O aluno est´a aqui. (male student) - A aluna est´a aqui. (female student) - O gato est´a aqui. (male cat) - A gata est´a aqui. (female cat) Q: Which of these translations would match the explanations, and which would not? A: The translations that would match the explanations are the ones that use the mas culine nouns and articles for the teacher, the student, and the cat, because they are the default forms when the gender is not specified in English. The translations that would not match the explanations are the ones that use the feminine nouns and articles for the teacher, the student, and the cat, because they imply that the gender is known or relevant in the context.

Figure 6.13: GPT-4 writing process-consistency tests for itself.

## Links

- Previous part: [6.2 Talking to Humans: Explainability (part 4)](/papers/sparks-of-agi/6-2-talking-to-humans-explainability-part-4.md)
- Next section: [7 Discriminative capabilities](/papers/sparks-of-agi/7-discriminative-capabilities.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

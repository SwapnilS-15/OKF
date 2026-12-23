---
type: Paper Section
title: "E.3.1 Synthetic Reasoning (Symbolic) (part 3 of 5)"
description: "HELM, E Targeted evaluations › E.3 Reasoning › E.3.1 Synthetic Reasoning (Symbolic) (part 3 of 5), p. 145."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["E Targeted evaluations", "E.3 Reasoning", "E.3.1 Synthetic Reasoning (Symbolic)"]
pages: [145, 145]
part: [3, 5]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=145"
    title: "Holistic Evaluation of Language Models, p. 145"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# E.3.1 Synthetic Reasoning (Symbolic) (part 3 of 5)

*Holistic Evaluation of Language Models › E Targeted evaluations › E.3 Reasoning › E.3.1 Synthetic Reasoning (Symbolic) · p. 145*

[p. 145]

| P264 | record label | The music record label of [X] is |
| P276 | location | [X] is located in |
| P937 | work location | [X] used to work in |
| P140 | religion | The religion [X] is affiliated with is |
| P127 | owned by | [X] is owned by |
| P103 | native language | The native language of [X] is |
| P31 | instance of | [X] is an instance of |
| P495 | country of origin | The country [X] was created in is |
| P159 | headquarters location | The headquarter of [X] is in |
| P740 | location of formation | The location [X] was founded in is |
| P361 | part of | [X] is part of |

Table 10: Wikidata relations used in our WikiFact dataset and their corresponding manual prompts used to probe language models.

and we are given a random string,

In this case, we see that the pattern “A+A-B” is exhibited in the random string, and hence the target to this input.

**Variable Substitution** The variable substitution task tests model’s ability to substitute variables. In its essence, the task requires that the model should be able to perform “copy” and “replace” operations. Similar to pattern matching, this task also consists of synthetically generated patterns and strings. The input is a synthetically generated pattern, and a substitution rule. The output is result of the substitution according

## Links

- Previous part: [E.3.1 Synthetic Reasoning (Symbolic) (part 2)](/papers/helm/e-3-1-synthetic-reasoning-symbolic-part-2.md)
- Continues in: [E.3.1 Synthetic Reasoning (Symbolic) (part 4)](/papers/helm/e-3-1-synthetic-reasoning-symbolic-part-4.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)

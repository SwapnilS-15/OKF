---
type: Paper Section
title: "E.3.1 Synthetic Reasoning (Symbolic) (part 5 of 5)"
description: "HELM, E Targeted evaluations › E.3 Reasoning › E.3.1 Synthetic Reasoning (Symbolic) (part 5 of 5), pp. 146–147."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["E Targeted evaluations", "E.3 Reasoning", "E.3.1 Synthetic Reasoning (Symbolic)"]
pages: [146, 147]
part: [5, 5]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=146"
    title: "Holistic Evaluation of Language Models, pp. 146–147"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# E.3.1 Synthetic Reasoning (Symbolic) (part 5 of 5)

*Holistic Evaluation of Language Models › E Targeted evaluations › E.3 Reasoning › E.3.1 Synthetic Reasoning (Symbolic) · pp. 146–147*

[p. 146]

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

Table 11: Wikidata relations used in our WikiFact dataset and their corresponding manual prompts used to probe language models.

to the substitution rule. As an example, we let the pattern to be,

A+A-B,

and the subsitution rule to be,

“Substitute A with beach and B with pear”.

Then the result of the substitution, i.e., the output should be,

[p. 147]

**Data.** We generate the data on the fly using a template and a selected list of characters, operators for

patterns and words for strings.

**Pre-processing.** No special pre-processing is performed beyond tokenization.

**Data Resources.** We created the dataset ourselves, with inspiration from (Wu et al., 2021).

## Links

- Previous part: [E.3.1 Synthetic Reasoning (Symbolic) (part 4)](/papers/helm/e-3-1-synthetic-reasoning-symbolic-part-4.md)
- Next section: [E.3.2 Synthetic Reasoning (Natural)](/papers/helm/e-3-2-synthetic-reasoning-natural.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)

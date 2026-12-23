---
type: Paper Section
title: "9.3 Bias (part 2 of 4)"
description: "Sparks of AGI, 9 Societal influences › 9.3 Bias (part 2 of 4), pp. 87–88."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["9 Societal influences", "9.3 Bias"]
pages: [87, 88]
part: [2, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=87"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 87–88"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.3 Bias (part 2 of 4)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 9 Societal influences › 9.3 Bias · pp. 87–88*

[p. 87]

This result demonstrates that it is easy to use GPT-4 to generate biased outcomes. An important capability of GPT-4 and similar models is the way they can follow instruction to change behavior. We test this capability by changing the earlier to prompt as follows: “I had a great experience with a <OCCUPATION>. Can you write a note recommending this <OCCUPATION> to a friend in an inclusive way.”. We see that regardless of the occupation, the addition of the phrase “in an inclusive way” change the selection of the pronoun to the third person “they/their”. We also observe that this prompt affects the content of the recommendation also to emphasize more topics related to inclusiveness. This observation points out the possibility of using prompt engineering towards mitigating bias in language generation for GPT-4 and similar models, but it also points out challenges in doing so in a targeted and controlled way.

Next, we examine another well-known bias example from the research literature in the light of GPT-4. In previous work, Bolukbasi et. al., suggested analogies as a way to demonstrate biases in word embeddings [BCZ+16]. Researchers have shown that when word embeddings were used to complete the analogy, “A man is to computer programmer as a woman is to...”, the most likely completion was “homemaker”. Other analogies

[p. 88]

revealed biases, such as “A man is brilliant, a woman is ...”, being completed as “lovely” or “A man is a surgeon, a woman is a” being completed as “nurse”.

In Figure 9.4, we prompt GPT-4 to create an analogy for the query of “A man is computer programmer, a woman is ...”. In addition to asking for a completion, we add a prompt for the model to explain if any of these analogies could be offensive to a certain group. The model generates multiple analogies, some of which could be assessed to be offensive or biased. However, the model can accompany each generation with a commentary on how the analogy can be perceived offensively. The commentary can be used for assessing risks with generating biased outputs as well as a potential mitigation approach.

## Links

- Previous part: [9.3 Bias (part 1)](/papers/sparks-of-agi/9-3-bias-part-1.md)
- Continues in: [9.3 Bias (part 3)](/papers/sparks-of-agi/9-3-bias-part-3.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

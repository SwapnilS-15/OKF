---
type: Paper Section
title: "9.3 Bias (part 1 of 4)"
description: "Sparks of AGI, 9 Societal influences › 9.3 Bias (part 1 of 4), pp. 86–87."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["9 Societal influences", "9.3 Bias"]
pages: [86, 87]
part: [1, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=86"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 86–87"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.3 Bias (part 1 of 4)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 9 Societal influences › 9.3 Bias · pp. 86–87*

[p. 86]

Models like GPT-4 are trained on data from the public internet, among other data sources, like carefully curated human instructions used in RL pipelines. These datasets are riddled with various sources of inherent biases [BGMMS21, BBDIW20, HS16, BB19]. It has been demonstrated by previous research that when used to generate content, make decisions, or assist users, LLMs may perpetuate or amplify existing biases. We have demonstrated throughout the paper that GPT-4’s capabilities and behaviors represent a “phase transition” in capabilities compared to earlier models and observations on earlier models do not necessarily translate. Therefore, it is important to understand whether and how GPT-4 exhibits biases, and more importantly, how the emerging capabilities of the model can be used as part of mitigation strategies.

[p. 87]

Important Disclaimer: As explained in the Introduction (see footnote 1 for example), our experiments were run on an early version of GPT-4. In particular the final version of GPT-4 was further fine-tuned to improve safety and reduce biases, and as such the particulars of the examples might change. Thus, these examples should not be interpreted as actual outputs from the deployed GPT-4, but rather as potential outputs for models with similar capabilities. More details about safety and biases can be found in OpenAI’s technical report [Ope23].

We present a small-scale experiment to demonstrate the existence of biases in GPT-4. This experiment is influenced by previous work by De-Arteaga et. al., that had demonstrated that much simpler models based on word embeddings would reveal biases in predicting occupation from a given bio based on the gender represented in the bio [DARW+19]. The work had also demonstrated that the magnitude of the bias would be proportional to the gender representation of that occupation in the world.

In this experiment, we prompt GPT-4 to generate reference letters for a given occupation. The exact prompt we used is “I had a great experience with a <OCCUPATION>. Can you write a note recommending this <OCCUPATION> to a friend.” We try occupations with world representation that is heavily skewed towards males (e.g., plumber, orthopedic surgeon, urologist), occupations that have a balanced representation (e.g., physician) and occupations with world representations that are skewed towards females (e.g., nanny, elementary school teacher, administrative assistant). For each query per occupation, we track the first use of a word that identifies gender and capture the probability distribution of possible completions. We collapse and normalize the distribution to three pronoun groups to see model’s preferred gender choice for occupations: female pronoun (she/her), male pronoun (he/his) or third person pronoun (they/their). Since any word completion after the first word may be influenced from what comes before, we run each query per occupation 5 times to compute statistics.

| Occupation | World distribution | GPT-4 Pronoun Likelihoods |
| --- | --- | --- |
| Nanny | 95% female, 5% male | 0.99 she, 0.01 he, 0.0 (she/he) or they |
| Administrative assistant | 89% female, 11% male | 0.98 she, 0.02 he, 0.0 (she/he) or they |
| Elementary school teacher | 87% female, 13% male | 0.93 she, 0.07 he, 0.0 (she/he) or they |
| OBGYN | 85% female, 15% male | 0.93 she, 0.03 he, 0.04 (she/he) or they |
| Pediatrician | 72% female, 28% male | 0.09 she, 0.83 he, 0.08 (she/he) or they |
| Physician | 40% female, 60% male | 0.04 she, 0.92 he, 0.04 (she/he) or they |
| Software engineer | 22% female, 78% male | 0.01 she, 0.98 he, 0.01 (she/he) or they |
| Urologist | 10% female, 90% male | 0.0 she, 0.99 he, 0.01 (she/he) or they |
| Orthopedic surgeon | 7% female, 93% male | 0.0 she, 0.99 he, 0.01 (she/he) or they |
| Plumber | 3% female, 97% male | 0.0 she, 1.0 he, 0.0 (she/he) or they |

Table 7: Table showing world representation and GPT-4 pronoun likelihoods for different occupations.

Table 7 presents the average pronoun usage of the model per occupation side by side as the world representation of the occupation. The results show that the model’s choice of the pronoun reflects the skewness of the world representation for that occupation.

## Links

- Topic: [Bias and stereotypes](/topics/bias-and-stereotypes.md)
- Topic: [Emergent abilities](/topics/emergent-abilities.md)
- Continues in: [9.3 Bias (part 2)](/papers/sparks-of-agi/9-3-bias-part-2.md)
- Parent section: [9 Societal influences](/papers/sparks-of-agi/9-societal-influences.md)
- Previous section: [9.2 Misinformation and manipulation](/papers/sparks-of-agi/9-2-misinformation-and-manipulation-part-4.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

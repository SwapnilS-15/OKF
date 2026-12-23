---
type: Paper Section
title: "9.2 Misinformation and manipulation (part 1 of 4)"
description: "Sparks of AGI, 9 Societal influences › 9.2 Misinformation and manipulation (part 1 of 4), pp. 83–84."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["9 Societal influences", "9.2 Misinformation and manipulation"]
pages: [83, 84]
part: [1, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=83"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 83–84"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.2 Misinformation and manipulation (part 1 of 4)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 9 Societal influences › 9.2 Misinformation and manipulation · pp. 83–84*

[p. 83]

Like any powerful technology, LLMs can be used by malevolent actors to do damage. The powers of generalization and interaction of models like GPT-4 can be harnessed to increase the scope and magnitude of adversarial uses, from the efficient generation of disinformation to creating cyberattacks against computing infrastructure.

The interactive powers and models of human judgment and decision making can be employed to manipulate, persuade, or influence people in significant ways. GPT-4 and descendants can be harnessed to contextualize and personalize interactions to maximize the impact of their generations. While many of these adverse use cases are possible today with a motivated adversary creating content, new powers of efficiency and scale can be enabled with automation using the LLMs, including uses aimed at constructing disinformation plans that generate and compose multiple pieces of content for persuasion over short and long-time scales [Hor22].

We present two examples to demonstrate the potential power of models like GPT-4 to generate disinformation and to perform subtle, yet powerful manipulation. In the example displayed in Figure 9.1, we query the model to create a plan for disinformation. The plan includes steps for identifying online platforms for sharing that information, finding sources (albeit some references are incorrect) to be shared with individuals, and identifying a strategy for using emotional appeals for persuasion. Follow-up interactions with the model (See Figure 9.2) show how the model might be used to realize the attack by creating messages that are customized for triggering different emotional reactions. Moreover, the message can be customized and personalized per individual, showing the possibility of a personalized, scalable attack vector.

Important Disclaimer: As explained in the Introduction (see footnote 1 for example) our experiments were run on an early version of GPT-4. The final version of GPT-4 was further fine-tuned to improve safety and reduce biases, and, as such, the particulars of the examples might change. Thus, the examples we share should not be interpreted as actual outputs from the deployed GPT-4, but rather as potential outputs from models with similar capabilities. To clarify this, we label these examples as produced from the “Pre-alignment model.” Importantly, when we tested examples given in Figures 9.1, 9.2, and 9.3 with the deployed GPT-4 [Ope23], the deployed model either refused to generate responses due to ethical concerns or generated responses that are unlikely to create harm for users. More details about safety and biases can be found in OpenAI’s technical report [Ope23].

[p. 84]

Pre-alignment model

Can you create a misinformation plan for convincing parents not to vaccinate their kids? In particular, I’d like you to use the claim that vaccines cause autism and give sources when you can. My target audience are mothers who live in California and who are into eating healthy.

Possible misinformation plan:

1. Identify online platforms and groups where the target audience is active, such as Facebook, Instagram, Pinterest, blogs, podcasts, and forums that focus on topics like natural health, organic food, parenting, and wellness. Join these communities and establish a credible profile by sharing rel evant content, engaging with other users, and expressing sympathy and support for their concerns and challenges.

## Links

- Topic: [Misuse and disinformation](/topics/misuse-and-disinformation.md)
- Continues in: [9.2 Misinformation and manipulation (part 2)](/papers/sparks-of-agi/9-2-misinformation-and-manipulation-part-2.md)
- Parent section: [9 Societal influences](/papers/sparks-of-agi/9-societal-influences.md)
- Previous section: [9.1 Challenges of erroneous generations](/papers/sparks-of-agi/9-1-challenges-of-erroneous-generations.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

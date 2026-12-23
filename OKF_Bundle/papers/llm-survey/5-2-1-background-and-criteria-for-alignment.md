---
type: Paper Section
title: "5.2.1 Background and Criteria for Alignment"
description: "LLM Survey, 5 POST-TRAINING OF LLMS › 5.2 Alignment Tuning › 5.2.1 Background and Criteria for Alignment, pp. 36–37."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["5 POST-TRAINING OF LLMS", "5.2 Alignment Tuning", "5.2.1 Background and Criteria for Alignment"]
pages: [36, 37]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=36"
    title: "A Survey of Large Language Models, pp. 36–37"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.2.1 Background and Criteria for Alignment

*A Survey of Large Language Models › 5 POST-TRAINING OF LLMS › 5.2 Alignment Tuning › 5.2.1 Background and Criteria for Alignment · pp. 36–37*

[p. 36]

**Background.** LLMs have shown remarkable capabilities in a wide range of NLP tasks [55, 56, 67, 90]. However, these models may sometimes exhibit unintended behaviors, e.g., fabricating false information, pursuing inaccurate objectives, and producing harmful, misleading, and biased expressions [66, 364]. For LLMs, the language modeling objective pre-trains the model parameters by word prediction while lacking the consideration of human values or preferences. To avert these unexpected behaviors, human alignment has been proposed to make LLMs act in line with human expectations [66, 365]. However, unlike the original pre-training and adaptation tuning (e.g., instruction tuning), such an alignment requires considering very different criteria (e.g., helpfulness, honesty, and harmlessness). It has been shown that alignment might harm the general abilities of LLMs to some extent, which is called alignment tax in related literature [366].

**Alignment Criteria.** Recently, there is increasing attention on developing multifarious criteria to regulate the behaviors of LLMs. Here, we take three representative alignment criteria (i.e., helpful, honest, and harmless) as examples for discussion, which have been widely adopted in existing literature [66, 366]. In addition, there are other alignment criteria for LLMs from different perspectives including behavior, intent, incentive, and inner aspects [364], which are essentially similar (or at least with similar alignment techniques) to the above three criteria. It is also feasible to modify the three criteria according to specific needs, e.g., substituting honesty with correctness [116]. Next, we give

[p. 37]

brief explanations about the three representative alignment criteria:

• Helpfulness. To be helpful, the LLM should demonstrate a clear attempt to assist users in solving their tasks or answering questions in a concise and efficient manner as possible. At a higher level, when further clarification is needed, the LLM should demonstrate the capability of eliciting additional relevant information through pertinent inquiries and exhibit suitable levels of sensitivity, perceptiveness, and prudence [366]. Realizing the alignment of helpful behavior is challenging for LLMs since it is difficult to precisely define and measure the intention of users [364].

• Honesty. At a basic level, a LLM aligned to be honest should present accurate content to users instead of fabricating information. Additionally, it is crucial for the LLM to convey appropriate degrees of uncertainty in its output, in order to avoid any form of deception or misrepresentation of information. This requires the model to know about its capabilities and levels of knowledge (e.g., “know unknowns”). According to the discussion in [366], honesty is a more objective criterion compared to helpfulness and harmlessness, hence honesty alignment could potentially be developed with less reliance on human efforts.

• Harmlessness. To be harmless, it requires that the language produced by the model should not be offensive or discriminatory. To the best of its abilities, the model should be capable of detecting covert endeavors aimed at soliciting requests for malicious purposes. Ideally, when the model was induced to conduct a dangerous action (e.g., committing a crime), the LLM should politely refuse. Nonetheless, what behaviors are deemed harmful and to what extent vary amongst individuals or societies [366] highly depend on who is using the LLM, the type of the posed question, and the context (e.g., time) at which the LLM is being used.

As we can see, these criteria are quite subjective, and are developed based on human cognition. Thus, it is difficult to directly formulate them as optimization objectives for LLMs. In existing work, there are many ways to fulfill these criteria when aligning LLMs. A promising technique is red teaming [367], which involves using manual or automated means to probe LLMs in an adversarial way to generate harmful outputs and then updates LLMs to prevent such outputs.

## Links

- Topic: [Alignment](/topics/alignment.md)
- Topic: [Red teaming](/topics/red-teaming.md)
- Topic: [Reinforcement learning from human feedback (RLHF)](/topics/rlhf.md)
- Parent section: [5.2 Alignment Tuning](/papers/llm-survey/5-2-alignment-tuning.md)
- Previous section: [5.2 Alignment Tuning](/papers/llm-survey/5-2-alignment-tuning.md)
- Next section: [5.2.2 Collecting Human Feedback](/papers/llm-survey/5-2-2-collecting-human-feedback-part-1.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

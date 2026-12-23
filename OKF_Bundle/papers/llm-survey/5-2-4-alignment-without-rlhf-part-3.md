---
type: Paper Section
title: "5.2.4 Alignment without RLHF (part 3 of 3)"
description: "LLM Survey, 5 POST-TRAINING OF LLMS › 5.2 Alignment Tuning › 5.2.4 Alignment without RLHF (part 3 of 3), p. 41."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["5 POST-TRAINING OF LLMS", "5.2 Alignment Tuning", "5.2.4 Alignment without RLHF"]
pages: [41, 41]
part: [3, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=41"
    title: "A Survey of Large Language Models, p. 41"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.2.4 Alignment without RLHF (part 3 of 3)

*A Survey of Large Language Models › 5 POST-TRAINING OF LLMS › 5.2 Alignment Tuning › 5.2.4 Alignment without RLHF · p. 41*

[p. 41]

• Auxiliary optimization objectives. Besides the primary cross-entropy loss, several studies propose auxiliary training loss to enhance the learning from the alignment data. First, since the responses of each instruction can be scored by the reward model, the ranking loss can be used to train the model to preserve the ranking order of these responses. For example, RRHF [397] samples responses from multi-ple sources, including model-generated responses, such as those derived from the model itself, ChatGPT, and GPT-4, as well as human-written responses, spanning both highquality and low-quality instances. To align with the scores from reward models, it further optimizes the ranking loss by encouraging the model to have a higher conditional log probability for the response with a higher ranking. Moreover, SLiC-HF [398] proposes to assess the similarity between model outputs and human preference via the distance in the latent space, and introduces specific calibration and regularization loss to calibrate the candidate sequences based on human-preference data. Similarly, the difference between positive and negative responses from the reward model can be employed to construct the regularization loss [399], to enhance the discrimination between positive and negative responses by LLMs. Second, to enhance the relatedness between the response and the instruction, some work adopts contrastive learning to push up the probability of correct instruction-response pairs while pushing down incorrect instruction-response pairs. Specifically, for an output response, the proposed approach in [400] contrasts the target instruction to the other irrelevant instructions. By doing so, it can enable the model to learn the right correlation between instructions and responses.

## Links

- Previous part: [5.2.4 Alignment without RLHF (part 2)](/papers/llm-survey/5-2-4-alignment-without-rlhf-part-2.md)
- Next section: [5.2.5 Remarks on SFT and RLHF](/papers/llm-survey/5-2-5-remarks-on-sft-and-rlhf-part-1.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

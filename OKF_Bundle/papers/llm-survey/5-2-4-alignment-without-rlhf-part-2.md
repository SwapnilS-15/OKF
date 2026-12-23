---
type: Paper Section
title: "5.2.4 Alignment without RLHF (part 2 of 3)"
description: "LLM Survey, 5 POST-TRAINING OF LLMS › 5.2 Alignment Tuning › 5.2.4 Alignment without RLHF (part 2 of 3), p. 41."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["5 POST-TRAINING OF LLMS", "5.2 Alignment Tuning", "5.2.4 Alignment without RLHF"]
pages: [41, 41]
part: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=41"
    title: "A Survey of Large Language Models, p. 41"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.2.4 Alignment without RLHF (part 2 of 3)

*A Survey of Large Language Models › 5 POST-TRAINING OF LLMS › 5.2 Alignment Tuning › 5.2.4 Alignment without RLHF · p. 41*

[p. 41]

(i.e., natural language instructions) governing AI behaviors. Based on these principles, LLMs will critique their own harmful responses and revise them repeatedly into finally aligned responses. Similarly, Self-Align [336] first adopts self-instruct [147] to generate instructions focusing on covering diverse topics. Then, the model is also prompted with multiple human-written principles that describe the rules of expected model behaviors (also with several incontext exemplars), to generate helpful, ethical, and reliable responses as alignment data. To mitigate the limit that the original SFT method can only learn from positive responses, FIGA [388] develops an improved supervised alignment approach, where both negative (the original output of low quality) and positive (the refined output by LLMs) responses are leveraged in a contrastive way, to enable LLMs to deeply understand what fine-grained revisions actually lead to good response.

• LLM based interactive approaches. Most existing approaches train LLMs in isolation, where LLMs are not present in actual environments to improve themselves through external feedback signals. As a comparison, humans learn social norms and values from interactions with others in social environments [389]. To mimic such a learning approach, Stable Alignment [193] builds a simulated interaction environment consisting of a number of LLM agents, where AI agents keep interacting with and each other, receiving feedback on improvement. Once a central agent receives an instruction, it produces a response and shares it with nearby agents. These critic agents generate feedback comprising ratings about the response and revision suggestions. Then the central agent would revise the original response following these suggestions. Such an alignment approach can be also extended to real-world environment with humans.

**Supervised Alignment Tuning.** After obtaining alignment data, it is also key to design suitable fine-tuning strategies for direct alignment. A straightforward approach is to optimize LLMs using the conventional sequence-to-sequence objective based on the alignment data. In addition to the conventional optimization objective, several studies further explore auxiliary losses that enhance the learning from the alignment data.

• Primary training objective. Since the alignment data typically consists of an input instruction and an output response, the primary training loss is still the traditional cross-entropy loss for sequence-to-sequence learning. Based on this loss, many studies propose a number of improvement variants for enhancing the supervised alignment tuning. For example, CoH [390] constructs the training data by prepending “A helpful answer:” and “An unhelpful answer:” to the annotated good and bad responses, respectively, and only compute losses for those response tokens with special masking. Quark [386] sorts model responses into different quantiles with varying alignment quality, it prepends a special reward token to each model response to represent the reward level of the response. These studies basically adopt the maximum likelihood objective, and employ instruction prefixes to guide the learning of human preference.

• Direct preference optimization. To better mimic the learning approach of RLHF in a supervised learning way,

DPO [391] proposes to reparameterize the response rewards using the policy model (i.e., the language model being optimized), and then the original reward modeling objective can be reformulated only based on the policy model. In this way, DPO removes the explicit reward modeling step, and optimizing the new learning objective that only involves the policy model is equivalent to optimizing the rewards. Based on DPO, existing work has proposed several improvement strategies for enhancing the effectiveness or efficiency, e.g., decomposing the optimization of positive responses and negative responses into two independent components [392] or removing the probability of the reference model in the objective function [393]. Furthermore, FIGA [388] designs a token-level contrastive loss that aims to encourage desirable tokens, penalize undesirable ones, and disregard trivial tokens. Despite the effectiveness, recent work has also revealed that DPO may have inherent limitations in several aspects. First, based on the analysis about the magnitude and gradient directions, recent work reveals that DPO might have difficulty in well balancing the learning of positive instances and negative instances [394]. In addition, as the reference model provides the reward scores for itself in DPO algorithm, a weak reference model would also influence the alignment performance [395], which can be enhanced by improved learning strategies [396] or well-trained policy model [395].

## Links

- Topic: [Reinforcement learning from human feedback (RLHF)](/topics/rlhf.md)
- Previous part: [5.2.4 Alignment without RLHF (part 1)](/papers/llm-survey/5-2-4-alignment-without-rlhf-part-1.md)
- Continues in: [5.2.4 Alignment without RLHF (part 3)](/papers/llm-survey/5-2-4-alignment-without-rlhf-part-3.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

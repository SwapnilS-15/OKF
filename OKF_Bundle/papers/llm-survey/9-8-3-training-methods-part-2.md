---
type: Paper Section
title: "9.8.3 Training Methods (part 2 of 2)"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.8 Complex Reasoning › 9.8.3 Training Methods (part 2 of 2), p. 95."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.8 Complex Reasoning", "9.8.3 Training Methods"]
pages: [95, 95]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=95"
    title: "A Survey of Large Language Models, p. 95"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.8.3 Training Methods (part 2 of 2)

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.8 Complex Reasoning › 9.8.3 Training Methods · p. 95*

[p. 95]

• Policy model. The policy model refers to the LLM that needs to be enhanced by the complex reasoning capacities. Typically, it should be warmed up through supervised finetuning with long CoT data, as outlined in the aforementioned method. The main purpose of this warm-up is to activate the long CoT reasoning mode, enabling the policy model to conduct appropriate explorations using a longform thought process. It is also recommended that the policy model possesses strong foundational capabilities, as this is crucial for eliciting high-reward actions in a more efficient way. An interesting attempt taken by DeepSeek-R1-Zero is to omit the supervised fine-tuning step. Instead, it leverages its strong instruction-following capacity to adhere to the response format and reasoning mode, guiding the model to generate formatted responses comprising two parts: thought and answer. This method uses a format reward to reinforce the correct reasoning mode.

• Reward model. To effectively guide the policy model, it is necessary to set an appropriate reward model in RL algorithms. As discussed in Section 5.2, RLHF employs a specially trained reward model to instruct the learning of the policy model. However, this approach has become less effective for long CoT reasoning, given the difficulty of training reliable reward models to assess the quality of long CoT reasoning processes. Consequently, existing approaches typically employ a verifiable reward model primarily built on reference answers (e.g., mathematical problems) or test samples (e.g., coding problems). Typically, the mathematical domain serves as the major source of training data, where

problems with specific answers are selected. The groundtruth answer is used to derive the reward scores, such as 1 for a correct solution and 0 for an incorrect solution. This might seem counterintuitive: how can a complex reasoning system be effectively developed using such a simple reward model? The explanation lies in the essence of RL: unlike supervised fine-tuning, it encourages the autonomous explorations of models through simple yet appropriate incentives. In this way, the complex reasoning capability can be well internalized within the model. In addition to the accuracy reward, other simple rewards can be considered, including completeness, avoidance of excessively long texts, and other formatting issues like repetition. OpenAI has proposed the reinforcement fine-tuning (ReFT) [1075] approach for tuning the o-series models to build domain-specific models, which also uses a simple accuracy reward to guide the training. One limitation of this reward model is that it can only utilize problems with definite and concise answers for training. More general task data, such as summarization, cannot be directly used for training. In such cases, incorporating a trainable reward model becomes necessary. However, as we have discussed, once this reasoning mode is elicited in specific domains, it can naturally generalize well across different domains.

• RL Training. After configuring the policy and reward models, suitable RL algorithms are selected to train the policy model [1076, 1077]. In Section 5.2, we provide a detailed implementation of the PPO algorithm, which can be applied directly for training such models. Nonetheless, PPO requires the maintenance and updating of an additional value model, which leads to high training costs, especially when scaling RL training. As a result, existing approaches [1070] often prefer more simplified RL algorithms, such as GRPO [1078] and RLOO [1079], which use heuristic methods to eliminate the need of a value model. These algorithms typically exhibit higher efficiency and demonstrate strong training performance, especially in long CoT reasoning. A critical factor to monitor during RL training is the response length of the reasoning models, as a longer average response length often corresponds to enhanced reasoning capabilities. Therefore, it is important to track the trends in average response lengths. With appropriate training, the model should show progressively longer response lengths, accompanied by simultaneous performance improvements. In fact, response length is directly connected to the test-time scaling law demonstrated by OpenAI. This law suggests that as more output tokens are generated, a model’s reasoning performance can improve substantially. Nonetheless, achieving stable and effective RL training is challenging and necessitates consideration of various factors, such as the selection of query problems (e.g., choosing problems that are challenging yet solvable by the model), the updating of the reference model (e.g., continually updating it as training progresses), and the enhancement of exploration strategies (e.g., sampling more responses with higher temperature settings).

56. [https://openai.com/index/learning-to-reason-with-llms/](https://openai.com/index/learning-to-reason-with-llms/)

## Links

- Previous part: [9.8.3 Training Methods (part 1)](/papers/llm-survey/9-8-3-training-methods-part-1.md)
- Next section: [9.8.4 Extended Discussion](/papers/llm-survey/9-8-4-extended-discussion.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

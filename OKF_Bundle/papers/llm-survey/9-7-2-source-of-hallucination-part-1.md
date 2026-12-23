---
type: Paper Section
title: "9.7.2 Source of Hallucination (part 1 of 2)"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.7 Hallucination › 9.7.2 Source of Hallucination (part 1 of 2), pp. 90–91."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.7 Hallucination", "9.7.2 Source of Hallucination"]
pages: [90, 91]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=90"
    title: "A Survey of Large Language Models, pp. 90–91"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.7.2 Source of Hallucination (part 1 of 2)

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.7 Hallucination › 9.7.2 Source of Hallucination · pp. 90–91*

[p. 90]

In this part, we will discuss the potential factors that might lead to hallucination for LLMs.

**Training Data.** The quality of training data significantly impacts the model’s output and is a primary source of hallucinations. Further, the distribution of training data also plays a key role in shaping the behaviors of LLMs. We next

[p. 91]

introduce the effect of training data on hallucinations from these two aspects.

• Data quality. In practice, the pre-training dataset is typically constructed by collecting diverse data from various sources. While increasing pre-training data can lead to improved model performance, low-quality data can severely damage the generation performance of large models. On the one hand, pre-training data may contain erroneous information, and the goal of training large models is to imitate and memorize the training data as possible. If inaccurate information frequently appears in the training data, the model may memorize and directly copy this content during generation, leading to the phenomenon known as “imitative falsehoods” [558]. On the other hand, pre-training data may contain biased content and the subjective views of its creators. Such biased content can severely affect the model’s learning of world knowledge, possibly leading to inappropriate representations.

• Data distribution. The distribution of pre-training data also significantly affects the model’s behavior. Firstly, regarding the recency factor, LLMs are typically trained on data from a limited period. As world knowledge continuously evolves, the model’s stored knowledge can become outdated, thereby likely leading to fabrications or outdated information when addressing questions beyond its knowledge scope. In terms of data composition, pre-training data may lack domain-specific knowledge, which would affect the model performance on tasks requiring specialized knowledge, such as medical or legal issues, and it will also result in significant hallucinations. Additionally, recent studies show that when addressing questions involving long-tail knowledge that appears infrequently in the training corpus, models are more likely to generate inaccurate content [1044].

**Training Methods.** The training process of LLMs typically includes two major stages: pre-training and post-training. Inappropriate training methods across the two stages are also likely to result in the hallucination behaviors of LLMs.

• Pre-training. Currently, the pre-training stage primarily employs the next token prediction method for model training. Recent studies [949] indicate that under the autoregressive training method, the model’s attention distribution tends to decay as the sequence length increases. This would prevent LLMs from effectively modeling long-range dependencies, potentially resulting in inference errors or hallucinations. Additionally, the teacher-forcing strategy is commonly used during the training of large models. In this approach, the correct tokens from the previous steps are used to predict the next token instead of the model output. However, during model inference, the model can only use its own generated content for subsequent predictions. This discrepancy between the training and generation phases leads to “exposure bias” [1047], which may in turn cause hallucination issues.

• Post-training. During the instruction-tuning process, existing works typically employ knowledge distillation to improve the model’s instruction-following ability. This involves using high-performance models (such as GPT-4) to generate large-scale instruction data and then fine-tuning weaker models with this data. However, these synthesized

data may contain hallucinated content, which might lead to more hallucinations for the trained model. Additionally, during the human alignment process, existing training methods may also cause hallucination issues. Some research work has revealed that LLMs may cater to human responses for earning higher rewards, likely resulting in answers that do not align with factual knowledge [1048].

**Response Generation.** Given the input prompt, LLMs employ decoding strategies (e.g., top-k sampling in Section 4.2.4) for generating the response. In this process, the prompt formulation and the decoding strategies potentially affect the generation behaviors of LLMs.

## Links

- Topic: [Hallucination](/topics/hallucination.md)
- Continues in: [9.7.2 Source of Hallucination (part 2)](/papers/llm-survey/9-7-2-source-of-hallucination-part-2.md)
- Parent section: [9.7 Hallucination](/papers/llm-survey/9-7-hallucination.md)
- Previous section: [9.7.1 Definition of Hallucination](/papers/llm-survey/9-7-1-definition-of-hallucination.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

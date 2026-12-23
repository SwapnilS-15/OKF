---
type: Paper Section
title: "9.4.3 Algorithm-level Optimization (part 1 of 2)"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.4 Analysis and Optimization for Model Inference › 9.4.3 Algorithm-level Optimization (part 1 of 2), p. 85."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.4 Analysis and Optimization for Model Inference", "9.4.3 Algorithm-level Optimization"]
pages: [85, 85]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=85"
    title: "A Survey of Large Language Models, p. 85"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.4.3 Algorithm-level Optimization (part 1 of 2)

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.4 Analysis and Optimization for Model Inference › 9.4.3 Algorithm-level Optimization · p. 85*

[p. 85]

In addition to system-level optimization methods, existing research work has proposed a series of improvements for autoregressive inference algorithms aimed at enhancing inference efficiency. This part introduces four typical inference optimization algorithms.

**Speculative Decoding.** Intuitively, the generation steps in language modeling have varied difficulty levels. For example, predicting the next word of “The founder of Microsoft is” may be more challenging than predicting the next word of “The founder of Microsoft is Bill”. Even a small model may successfully predict the answer in this case. Based on this idea, speculative decoding [987, 988] has been proposed to accelerate the inference speed. Specifically, it employs a relatively smaller yet more efficient model (such as an ngram statistical model or a small pre-trained model) to autoregressively generate several tokens. Then, a larger model then verifies these tokens, determining whether each token is the top-ranked prediction at the each generation step. The small and large models iteratively repeat this process until decoding is complete. Speculative decoding can lead to a notable 2× to 3× speedup without compromising the generation quality. Researchers further suggest several variants to improve the efficiency of this approach, such as a learningbased method to combine several small models [989] and a stage-wise acceleration which employs a more smaller model to accelerate the small model first [990].

**Cascade Inference.** Cascade inference optimizes the inference efficiency by addressing requests of varying difficulty with models of different scales. FrugalGPT [991] introduces a series of models arranged by efficiency from high to low, sequentially processing a request through these models. A specially trained binary classification model then evaluates whether the generated result meets the task requirements. If the result is deemed reliable, subsequent models would be bypassed, thus improving the inference speed. This strategy can be applied to various open-source models and commercial APIs, allowing for the flexible adjustment the classification threshold to balance inference efficiency and generation quality according to specific needs. For reasoning tasks, researchers [992] further propose to utilize the self-consistency [429] of generated answers to evaluate the quality of the small model: the large model is employed for generation only when the small model’s answers exhibit a low consistency.

**Non-autoregressive Decoding.** Existing decoding methods predominantly adopt the autoregressive mechanism, generating tokens one by one, which is a primary reason for lower inference efficiency. Therefore, non-autoregressive decoding [993] has been proposed by generating all tokens based on the input at once. However, the generation quality

of this method still largely lags behind autoregressive methods. To improve the quality of the generated text, several studies attempt to combine both decoding methods, proposing semi-autoregressive decoding methods [994] that generate a group of tokens (e.g., 3 to 10 tokens) at each step and use these tokens as input to generate the next group. However, existing mainstream LLMs are pre-trained to predict the next token, making direct non- or semi-autoregressive generation infeasible. To address this, Medusa [995] trains two additional prediction heads on the Vicuna model to predict the second and third tokens respectively, thereby achieving the generation of three tokens simultaneously. However, due to the decreased generation quality, these methods have been rarely used directly in practice, but are more often combined with other methods (e.g., speculative decoding) to accelerate the inference process of LLMs. For instance, after Medusa generates three tokens in parallel, the original Vicuna model would still be employed to verify the generation quality.

## Links

- Continues in: [9.4.3 Algorithm-level Optimization (part 2)](/papers/llm-survey/9-4-3-algorithm-level-optimization-part-2.md)
- Parent section: [9.4 Analysis and Optimization for Model Inference](/papers/llm-survey/9-4-analysis-and-optimization-for-model-inference.md)
- Previous section: [9.4.2 System-level Optimization](/papers/llm-survey/9-4-2-system-level-optimization-part-3.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

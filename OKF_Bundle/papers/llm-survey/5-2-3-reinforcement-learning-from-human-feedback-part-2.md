---
type: Paper Section
title: "5.2.3 Reinforcement Learning from Human Feedback (part 2 of 3)"
description: "LLM Survey, 5 POST-TRAINING OF LLMS › 5.2 Alignment Tuning › 5.2.3 Reinforcement Learning from Human Feedback (part 2 of 3), p. 39."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["5 POST-TRAINING OF LLMS", "5.2 Alignment Tuning", "5.2.3 Reinforcement Learning from Human Feedback"]
pages: [39, 39]
part: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=39"
    title: "A Survey of Large Language Models, p. 39"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.2.3 Reinforcement Learning from Human Feedback (part 2 of 3)

*A Survey of Large Language Models › 5 POST-TRAINING OF LLMS › 5.2 Alignment Tuning › 5.2.3 Reinforcement Learning from Human Feedback · p. 39*

[p. 39]

MHA Adapter FFN Adapter
Layer #N
Prefix
Layer #N
Layer #N
Wdown
…
…
…
…
LoRA
MHA Adapter FFN Adapter
Prefix
Layer #1
Layer #1
Layer #1
Wdown
Prompt       Input
Input
Input
Input
(a) Adapter Tuning
(b) Prefix Tuning
(c) Prompt Tuning
(d) Low-Rank Adapation

Fig. 13: An illustration of four different parameter-efficient fine-tuning methods. MHA and FFN denote the multi-head attention and feed-forward networks in the Transformer layer, respectively.

by reusing the best ranked samples with higher rewards.

**Practical Strategies for RLHF.** Although RLHF is promising to effectively improve the alignment of LLMs with humans, it is practically challenging for researchers to successfully implement it. In this part, we focus on discussing several useful strategies and tricks for improving the effectiveness and efficiency of RLHF. Concretely, we focus on the effective training of reward models, efficient and effective RL training, respectively.

• Effective reward model training. Despite that InstructGPT used a small reward model (6B GPT model), increasing work [99] has shown it is often more effective to use a large reward model (e.g., equal or greater than the original model size), since large reward models generally perform better in judging the quality of the LLM generated outputs. In LLaMa 2 [99], pretrained chat model checkpoints are used to initialize the reward model, they argue that such an approach can effectively reduce the information mismatch between the model to be aligned and the reward model by sharing the same pre-training knowledge. Whereas, it is common to encounter the overfitting problem when training large-scale reward models. As a simple yet effective solution, existing work [372, 373] has introduced the LM loss on the preferred response of the input prompt from the human-annotated alignment dataset as a regularizer, which alleviates the overfitting of the reward model on the binary classification task. In addition, as there are multiple criteria for alignment (e.g., helpfulness and honesty), it is often difficult to train a single reward model that can satisfy all the alignment criteria. Therefore, it is useful to train multiple reward models that focus on different alignment criteria [99], and compute the final reward based on the produced ones from them via special combination strategies (e.g., mean pooling and weighted sum). Such a way enables more flexible rules or standards on multiple criteria, e.g., relaxing the requirement on helpfulness while posing more strict limits on harmfulness.

• Effective RL training. As the RL training process tends to be unstable and hyper-parameter sensitive, it is suggested that the language model should be well supervised finetuned before RL training, so as to reaching a good model capacity. A commonly-used way is to fine-tune the LLM on its best outputs of the prompts (referred to as rejection sampling or best-of-N) from the alignment dataset until convergence before RL. Given a prompt, the LLM would first produce N outputs via the sampling algorithm, and then the best candidate from the model will be selected

by the reward model for learning. After fine-tuning the LLM on the best samples until convergence, the RL process will be performed to further improve the performance. LLaMA 2 [99] has successively trained five versions of RLHF models, where the LLM has been progressively improved with the improvement of the reward models. In this way, the collected prompts and annotations of human preference data can better reflect the issues of the current model checkpoint, thus making special tuning to address these issues. In addition, LLaMA 2 also adds samples from prior iterations into the subsequent ones, to alleviate the possible capacity regression issue during iterative optimization.

• Efficient RL training. As the RL training requires to iterate the inference process of both the LLM and reward models, it would greatly increase the total memory and computation cost, especially for larger reward models and LLMs. As a practical trick, we can deploy the reward model on a separate server, and invoke the corresponding API to work with the LLM on its own server. In addition, as RLHF requires the LLM to generate multiple candidate outputs, instead of calling the sample decoding procedure for multiple times, it is more efficient to utilize the beam search decoding algorithm. It only needs to perform onepass decoding for response generation, meanwhile such a strategy can also enhance the diversity of the generated candidate responses.

## Links

- Previous part: [5.2.3 Reinforcement Learning from Human Feedback (part 1)](/papers/llm-survey/5-2-3-reinforcement-learning-from-human-feedback-part-1.md)
- Continues in: [5.2.3 Reinforcement Learning from Human Feedback (part 3)](/papers/llm-survey/5-2-3-reinforcement-learning-from-human-feedback-part-3.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

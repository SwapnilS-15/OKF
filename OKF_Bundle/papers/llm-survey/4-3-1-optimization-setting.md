---
type: Paper Section
title: "4.3.1 Optimization Setting"
description: "LLM Survey, 4 PRE-TRAINING › 4.3 Model Training › 4.3.1 Optimization Setting, pp. 28–29."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["4 PRE-TRAINING", "4.3 Model Training", "4.3.1 Optimization Setting"]
pages: [28, 29]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=28"
    title: "A Survey of Large Language Models, pp. 28–29"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.3.1 Optimization Setting

*A Survey of Large Language Models › 4 PRE-TRAINING › 4.3 Model Training › 4.3.1 Optimization Setting · pp. 28–29*

[p. 28]

For parameter optimization of LLMs, we present the commonly used settings for batch training, learning rate, optimizer, and training stability.

**Batch Training.** For language model pre-training, existing work generally sets the batch size to a large number (e.g., 2,048 examples or 4M tokens) to improve the training stability and throughput. For LLMs such as GPT-3 and PaLM, they have introduced a new strategy that dynamically increases the batch size during training, ultimately reaching a million scale. Specifically, the batch size of GPT-3 is gradually increasing from 32K to 3.2M tokens. Empirical results have demonstrated that the dynamic schedule of batch size can effectively stabilize the training process of LLMs [56].

**Learning Rate.** Existing LLMs usually adopt a similar learning rate schedule with the warm-up and decay strategies during pre-training. Specifically, in the initial 0.1% to 0.5% of the training steps, a linear warm-up schedule is employed for gradually increasing the learning rate to the maximum value that ranges from approximately 5 × 10−5 to 1 × 10−4 (e.g., 6 × 10−5 for GPT-3). Then, a cosine decay strategy is adopted in the subsequent steps, gradually reducing the learning rate to approximately 10% of its maximum value, until the convergence of the training loss.

**Optimizer.** The Adam optimizer [318] and AdamW optimizer [319] are widely utilized for training LLMs (e.g., GPT-3), which are based on adaptive estimates of lower-order moments for first-order gradient-based optimization. Commonly, its hyper-parameters are set as follows: β1 = 0.9, β2 = 0.95 and ϵ = 10. Meanwhile, the Adafactor optimizer [320] has also been utilized in training LLMs (e.g., PaLM and T5), which is a variant of the Adam optimizer specially designed for conserving GPU memory during training. The hyper-parameters of the Adafactor optimizer are set as: β1 = 0.9 and β2 = 1.0 − k, where k denotes the number of training steps.

**Stabilizing the Training.** During the pre-training of LLMs, it often suffers from the training instability issue, which may cause the model collapse. To address this issue, weight decay and gradient clipping have been widely utilized, where existing studies [55, 78, 90, 93, 113] commonly set the threshold of gradient clipping to 1.0 and weight decay rate to 0.1. However, with the scaling of LLMs, the training loss spike is also more likely to occur, leading to unstable

[p. 29]

TABLE 8: Detailed optimization settings of several existing LLMs.

|  | Batch Size | Learning |  |  |  | Precision | Weight | Grad |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Model | (#tokens) | Rate | Warmup | Decay Method | Optimizer | Type | Decay | Clip | Dropout |
| GPT3 (175B) | 32K→3.2M | 6 × 10 | yes | cosine decay to 10% | Adam | FP16 | 0.1 | 1.0 | - |
| PanGu-α (200B) | - | 2 × 10 | - | - | Adam | - | 0.1 | - | - |
| OPT (175B) | 2M | 1.2 × 10 | yes | manual decay | AdamW | FP16 | 0.1 | - | 0.1 |
| PaLM (540B) | 1M→4M | 1 × 10 | no | inverse square root | Adafactor | BF16 | lr | 1.0 | 0.1 |
| BLOOM (176B) | 4M | 6 × 10 | yes | cosine decay to 10% | Adam | BF16 | 0.1 | 1.0 | 0.0 |
| MT-NLG (530B) | 64 K→3.75M | 5 × 10 | yes | cosine decay to 10% | Adam | BF16 | 0.1 | 1.0 | - |
| Gopher (280B) | 3M→6M | 4 × 10 | yes | cosine decay to 10% | Adam | BF16 | - | 1.0 | - |
| Chinchilla (70B) | 1.5M→3M | 1 × 10 | yes | cosine decay to 10% | AdamW | BF16 | - | - | - |
| Galactica (120B) | 2M | 7 × 10 | yes | linear decay to 10% | AdamW | - | 0.1 | 1.0 | 0.1 |
| LaMDA (137B) | 256K | - | - | - | - | BF16 | - | - | - |
| Jurassic-1 (178B) | 32 K→3.2M | 6 × 10 | yes | - | - | - | - | - | - |
| LLaMA (65B) | 4M | 1.5 × 10 | yes | cosine decay to 10% | AdamW | - | 0.1 | 1.0 | - |
| LLaMA 2 (70B) | 4M | 1.5 × 10 | yes | cosine decay to 10% | AdamW | - | 0.1 | 1.0 | - |
| Falcon (40B) | 2M | 1.85 × 10 | yes | cosine decay to 10% | AdamW | BF16 | 0.1 | - | - |
| GLM (130B) | 0.4M→8.25M | 8 × 10 | yes | cosine decay to 10% | AdamW | FP16 | 0.1 | 1.0 | 0.1 |
| T5 (11B) | 64K | 1 × 10 | no | inverse square root | AdaFactor | - | - | - | 0.1 |
| ERNIE 3.0 Titan (260B) | - | 1 × 10 | - | - | Adam | FP16 | 0.1 | 1.0 | - |
| PanGu-Σ (1.085T) | 0.5M | 2 × 10 | yes | - | Adam | FP16 | - | - | - |

training. To mitigate this problem, PaLM [56] and OPT [90] use a simple strategy that restarts the training process from an earlier checkpoint before the occurrence of the spike and skips over the data that may have caused the problem. Further, GLM [93] finds that the abnormal gradients of the embedding layer usually lead to spikes, and proposes to shrink the embedding layer gradients to alleviate it.

## Links

- Topic: [Self-supervised pre-training](/topics/self-supervised-pretraining.md)
- Parent section: [4.3 Model Training](/papers/llm-survey/4-3-model-training.md)
- Previous section: [4.3 Model Training](/papers/llm-survey/4-3-model-training.md)
- Next section: [4.3.2 Scalable Training Techniques](/papers/llm-survey/4-3-2-scalable-training-techniques-part-1.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

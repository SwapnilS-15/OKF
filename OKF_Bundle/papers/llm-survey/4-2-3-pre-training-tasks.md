---
type: Paper Section
title: "4.2.3 Pre-training Tasks"
description: "LLM Survey, 4 PRE-TRAINING › 4.2 Architecture › 4.2.3 Pre-training Tasks, p. 26."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["4 PRE-TRAINING", "4.2 Architecture", "4.2.3 Pre-training Tasks"]
pages: [26, 26]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=26"
    title: "A Survey of Large Language Models, p. 26"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.2.3 Pre-training Tasks

*A Survey of Large Language Models › 4 PRE-TRAINING › 4.2 Architecture › 4.2.3 Pre-training Tasks · p. 26*

[p. 26]

Pre-training plays a key role that encodes general knowledge from large-scale corpus into the massive model parameters. For training LLMs, there are two commonly used pre-training tasks, namely language modeling and denoising autoencoding.

**Language Modeling.** The language modeling task (LM) is the most commonly used objective to pre-train decoder-only LLMs, e.g., GPT3 [55] and PaLM [56]. Given a sequence of tokens x = {x1, . . . , xn}, the LM task aims to autoregressively predict the target tokens xi based on the preceding tokens <i in a sequence. A general training objective is to maximize the following likelihood:

Since most language tasks can be cast as the prediction problem based on the input, these decoder-only LLMs might be potentially advantageous to implicitly learn how to accomplish these tasks in a unified LM way. Some studies have also revealed that decoder-only LLMs can be naturally transferred to certain tasks by autoregressively predicting the next tokens [26, 55], without fine-tuning. An important variant of LM is the prefix language modeling task, which is designed for pre-training models with the prefix decoder architecture. The tokens within a randomly selected prefix would not be used in computing the loss of prefix language modeling. With the same amount of tokens seen during pre-training, prefix language modeling performs slightly worse than language modeling, since fewer tokens in the sequence are involved for model pre-training [29].

**Denoising Autoencoding.** In addition to conventional LM, the denoising autoencoding task (DAE) has also been widely used to pre-train language models [24, 82]. The inputs x\x˜ for DAE task are corrupted text with randomly replaced spans. Then, the language models are trained to recover the replaced tokens x˜. Formally, the training objective of DAE is denoted as follows:

However, the DAE task seems to be more complicated in implementation than LM task. As a result, it has not been widely used to pre-train large language models. Existing LLMs that take DAE as pre-training objectives include T5 [82] and GLM-130B [93]. These models are mainly trained to recover the replaced spans in an autoregressive way.

**Mixture-of-Denoisers.** Mixture-of-Denoisers (MoD) [89], also known as UL2 loss, was introduced as a unified objective for pre-training language models. MoD regards both

I am sleepy. I start a pot of

coffee   0.661   strong   0.008  soup    0.005
water   0.119   black   0.008   . . .        . . .
tea     0.057  hot     0.007  happy  4.3e-6
rice     0.017   oat     0.006  Boh    4.3e-6
chai    0.012   beans   0.006   . . .        . . .

Fig. 10: The probability distribution over the vocabulary in descending order for the next token of the context “I am sleepy. I start a pot of ”. For ease of discussion, this example is given in word units instead of subword units.

LM and DAE objectives as different types of denoising tasks, namely S-denoiser (LM), R-denoiser (DAE, short span and low corruption), and X-denoiser (DAE, long span or high corruption). Among the three denoising tasks, S-denoiser is similar to the conventional LM objective (Equation (6)), while R-denoiser and X-denoiser are similar to DAE objectives (Equation (7)) but differ from each other in the lengths of spans and ratio of corrupted text. For input sentences started with different special tokens (i.e., {[R], [S], [X]}), the model will be optimized using the corresponding denoisers. MoD has been applied in the latest PaLM 2 model [120].

## Links

- Topic: [Self-supervised pre-training](/topics/self-supervised-pretraining.md)
- Topic: [Transformer architecture](/topics/transformer.md)
- Parent section: [4.2 Architecture](/papers/llm-survey/4-2-architecture.md)
- Previous section: [4.2.2 Detailed Configuration](/papers/llm-survey/4-2-2-detailed-configuration-part-3.md)
- Next section: [4.2.4 Decoding Strategy](/papers/llm-survey/4-2-4-decoding-strategy-part-1.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

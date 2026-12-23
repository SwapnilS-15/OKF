---
type: Paper Section
title: "5.3.2 Parameter-Efficient Fine-Tuning on LLMs"
description: "LLM Survey, 5 POST-TRAINING OF LLMS › 5.3 Parameter-Efficient Model Adaptation › 5.3.2 Parameter-Efficient Fine-Tuning on LLMs, p. 44."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["5 POST-TRAINING OF LLMS", "5.3 Parameter-Efficient Model Adaptation", "5.3.2 Parameter-Efficient Fine-Tuning on LLMs"]
pages: [44, 44]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=44"
    title: "A Survey of Large Language Models, p. 44"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.3.2 Parameter-Efficient Fine-Tuning on LLMs

*A Survey of Large Language Models › 5 POST-TRAINING OF LLMS › 5.3 Parameter-Efficient Model Adaptation › 5.3.2 Parameter-Efficient Fine-Tuning on LLMs · p. 44*

[p. 44]

With the rising of LLMs, efficient tuning has attracted increasing research attention for developing a more lightweight adaptation approach in downstream tasks.

In particular, LoRA [149] has been widely applied to open-source LLMs (e.g., LLaMA and BLOOM) for parameter-efficient fine-tuning. Among these research attempts, LLaMA and its variants have gained much attention for parameter-efficient tuning. For example, Alpaca-LoRA [148] has been trained using LoRA as a lightweight tuned version of Alpaca [146] (a fine-tuned 7B LLaMA model with 52K human demonstrations of instruction following). There are extensive explorations of Alpaca-LoRA ranging in different languages or model sizes, which can be found in the collection page. A recent study LLaMA-Adapter [417] inserts learnable prompt vectors into each Transformer layer, in which zero-initialized attention has been proposed to improve the training by mitigating the influence of under-fitted prompt vectors. They also extend this approach to a multi-modal setting, e.g., visual question answering.

Further, an empirical study [407] has been conducted to examine the effect of different tuning methods on language models. They compare four efficient tuning methods including serial adapter tuning [406], parallel adapter tuning [408, 418], and LoRA [149], on three open-source LLMs, namely GPT-J (6B), BLOOM (7.1B) and LLaMA (7B), for evaluation. Based on the experimental results on six math reasoning datasets, they show that these efficient-tuning methods under-perform the reference baseline GPT-3.5 on difficult tasks, while achieving a comparable performance on simple tasks. Overall, LoRA performs relatively well among these comparison methods, using significantly fewer trainable parameters.

As an important resource, the library PEFT [419] (standing for parameter-efficient fine-tuning) has been released on GitHub. It has included several widely used efficient tuning methods, including LoRA [149]/AdaLoRA [414], prefixtuning [404, 409], P-Tuning [410], and prompt-tuning [405]. Further, it supports a number of language models such as GPT-2 and LLaMA, and also covers several representative vision Transformer models (e.g., ViT and Swin Transformer).

As discussed in Section 5.3.1, there have been a large number of efficient tuning methods proposed in the existing literature. However, most of these approaches are tested on small-sized pre-trained language models, instead of the LLMs. So far, there still lacks a thorough investigation on the effect of different efficient tuning methods on large-sized language models at different settings or tasks.

## Links

- Topic: [LLaMA](/topics/llama.md)
- Topic: [Parameter-efficient fine-tuning (PEFT)](/topics/parameter-efficient-fine-tuning.md)
- Parent section: [5.3 Parameter-Efficient Model Adaptation](/papers/llm-survey/5-3-parameter-efficient-model-adaptation.md)
- Previous section: [5.3.1 Parameter-Efficient Fine-Tuning Methods](/papers/llm-survey/5-3-1-parameter-efficient-fine-tuning-methods-part-2.md)
- Next section: [6 UTILIZATION](/papers/llm-survey/6-utilization.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

---
type: Paper Section
title: "5.3.1 Parameter-Efficient Fine-Tuning Methods (part 1 of 2)"
description: "LLM Survey, 5 POST-TRAINING OF LLMS › 5.3 Parameter-Efficient Model Adaptation › 5.3.1 Parameter-Efficient Fine-Tuning Methods (part 1 of 2), p. 43."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["5 POST-TRAINING OF LLMS", "5.3 Parameter-Efficient Model Adaptation", "5.3.1 Parameter-Efficient Fine-Tuning Methods"]
pages: [43, 43]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=43"
    title: "A Survey of Large Language Models, p. 43"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.3.1 Parameter-Efficient Fine-Tuning Methods (part 1 of 2)

*A Survey of Large Language Models › 5 POST-TRAINING OF LLMS › 5.3 Parameter-Efficient Model Adaptation › 5.3.1 Parameter-Efficient Fine-Tuning Methods · p. 43*

[p. 43]

In existing literature, parameter-efficient fine-tuning [149, 404, 405] has been an important topic that aims to reduce the number of trainable parameters while retaining a good performance as possible. In what follows, we briefly review four parameter-efficient fine-tuning methods for Transformer language models, including adapter tuning, prefix tuning, prompt tuning and LoRA. The illustration of these four methods are shown in Figure 13.

**Adapter Tuning**. Adapter tuning incorporates small neural network modules (called adapter) into the Transformer models [406]. To implement the adapter module, a bottleneck architecture has been proposed in [406, 407], which first compresses the original feature vector into a smaller dimension (followed by a nonlinear transformation) and then recovers it to the original dimension. The adapter modules would be integrated into each Transformer layer, typically using a serial insertion after each of the two core parts (i.e., attention layer and feed-forward layer) of a Transformer layer. Alternatively, parallel adapters [408] can be also used in Transformer layers, where it places two adapter modules in parallel with the attention layer and feed-forward layer accordingly. During fine-tuning, the adapter modules would be optimized according to the specific task goals, while the parameters of the original language model are frozen in this process. In this way, we can effectively reduce the number of trainable parameters during fine-tuning.

**Prefix Tuning**. Prefix tuning [404] prepends a sequence of prefixes, which are a set of trainable continuous vectors, to each Transformer layer in language models. These prefix vectors are task-specific, which can be considered as virtual token embeddings. To optimize the prefix vectors, a reparameterization trick [404] has been proposed by learning a MLP function that maps a smaller matrix to the parameter matrix of prefixes, instead of directly optimizing the pre-fixes. It has been shown that this trick is useful for stable training. After optimization, the mapping function would be discarded, and only the derived prefix vectors are kept to enhance task-specific performance. Since only the prefix parameters would be trained, it can lead to a parameterefficient model optimization. Similar to prefix tuning, ptuning v2 [409] incorporates layer-wise prompt vectors into

**Prompt Tuning**. Different from prefix tuning, prompt tuning [405, 410] mainly focuses on incorporating trainable prompt vectors at the input layer. Based on the discrete prompting methods [412, 413], it augments the input text by including a group of soft prompt tokens (either in a free form [410] or a prefix form [405]), and then takes the prompt-augmented input to solve specific downstream tasks. In implementation, task-specific prompt embeddings are combined with the input text embeddings, which are subsequently fed into language models. P-tuning [410] has proposed a free form to combine the context, prompt and target tokens, which can be applied to the architectures for both natural language understanding and generation. They further learn the representations of soft prompt tokens by a bidirectional LSTM. Another representative approach [405] named prompt tuning directly prepends prefix prompts to the input. During training, only the prompt embeddings would be learned according to task-specific supervisions. Since this method only includes a small number of trainable parameters at the input layer, it has been found that the performance highly relies on the model capacity of the underlying language models [405].

**Low-Rank Adaptation (LoRA)**. LoRA [149] imposes the low-rank constraint for approximating the update matrix at each dense layer, so as to reduce the trainable parameters for adapting to downstream tasks. Consider the case of optimizing a parameter matrix W. The update process can be written in a general form as: W ← W + ∆W. The basic idea of LoRA is to freeze the original matrix W ∈ Rm×n while approximating the parameter update ∆W by lowrank decomposition matrices, i.e., ∆W = A · B⊤, where A ∈ R×k and B ∈ R×k are the trainable parameters for task adaptation and k ≪ min(m, n) is the reduced rank. The major merit of LoRA is that it can largely save the memory and storage usage (e.g., VRAM). Further, one can only keep a single large model copy, while maintaining a number of task-specific low-rank decomposition matrices for adapting to different downstream tasks. Further, several studies have also discussed how to set the rank in a more principled approach, e.g., importance score based allocation [414] and search-free optimal rank selection [415].

Besides the above methods, there is extensive research on efficient tuning of Transformer language models. However, a more comprehensive discussion of efficient tuning is beyond the scope of this article, which can be found in the related papers on this topic [408, 416].

## Links

- Topic: [Parameter-efficient fine-tuning (PEFT)](/topics/parameter-efficient-fine-tuning.md)
- Continues in: [5.3.1 Parameter-Efficient Fine-Tuning Methods (part 2)](/papers/llm-survey/5-3-1-parameter-efficient-fine-tuning-methods-part-2.md)
- Parent section: [5.3 Parameter-Efficient Model Adaptation](/papers/llm-survey/5-3-parameter-efficient-model-adaptation.md)
- Previous section: [5.3 Parameter-Efficient Model Adaptation](/papers/llm-survey/5-3-parameter-efficient-model-adaptation.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

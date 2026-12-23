---
type: Paper Section
title: "9.1.1 Scaling Position Embeddings"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.1 Long Context Modeling › 9.1.1 Scaling Position Embeddings, pp. 78–79."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.1 Long Context Modeling", "9.1.1 Scaling Position Embeddings"]
pages: [78, 79]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=78"
    title: "A Survey of Large Language Models, pp. 78–79"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.1.1 Scaling Position Embeddings

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.1 Long Context Modeling › 9.1.1 Scaling Position Embeddings · pp. 78–79*

[p. 78]

Transformer-based LLMs can learn effective position embeddings within the maximum training length. When adapting LLMs to language tasks beyond the maximum training length, it is necessary to scale to larger position indices. Specially, some position embedding methods have been shown to possess a certain degree of ability to generalize to text beyond the training length, which is termed as extrapolation capability, including T5 bias [82], ALiBi [283], xPos [296] and even NoPE [939]. However, as one of the mainstream position embedding methods, RoPE exhibits limited extrapolation ability in empirical studies [259]. In the following, we discuss several methods that adapt RoPE to longer texts.

• Direct model fine-tuning. To adapt LLMs to a long context window, a straightforward approach is to directly fine-tune the models on long texts with the target length. The context extension can be scheduled with gradually increased lengths in a multi-stage manner (e.g., 2K → 8K → 32K). To conduct effective extension, it often requires specially prepared long text data for training (Section 9.1.3), and data quality plays a critical role in improving LLM’s long context capacities [940]. However, such a direct finetuning approach tends to be inherently slow when adapting LLMs for long texts [259].

• Position interpolation. This method downscales the position indices within the original context window, to avoid out-of-distribution rotation angles during pre-training [259, 941]. Specifically, this approach multiplies all position indices by a scaling coefficient L/L′ (L < L′), where L and L′ denote the original and target context window length, respectively. Experimental results [259] have shown that this method can extend the context window effectively and efficiently, compared to the above approach of direct model fine-tuning. However, it is worth noting that this technique may have an adverse impact on the model’s performance when handling normal texts within the original context window [259, 942].

• Position truncation. To mitigate the challenges posed by out-of-distribution rotation angles, another practical approach is to truncate longer relative positions to satisfy the requirement of the maximum training length. ReRoPE and LeakyReRoPE [943] introduce a pre-defined window length for truncation, which is smaller than the maximum training length. Specifically, position indices within this pre-defined window would be retained, while those indices beyond the window are either truncated to the pre-defined window length or interpolated to align with the maximum training length. This strategy can preserve the attention mechanism with the neighbor tokens (within the window length), and further enhance the extrapolation capacity. However, this approach needs to compute the attention matrices twice, accommodating additional computational costs.

• Base modification. Since LLMs are usually trained with a pre-set maximum training length, wavelengths in certain dimensions of RoPE may exceed the training length for longer text [295], on which language models may not be sufficiently trained, i.e., training data can’t cover a complete rotation cycle. Thus, when processing long text, some rotation angles for certain dimensions would never be seen in the training phase [351]. Formally, given a fixed rotation

[p. 79]

angle t · θi, a smaller basis θi allows for a greater distance t, i.e., enabling the modeling of longer texts [254, 295, 940]. According to the formula θi = b(i−1)/d in Equation 4, decreasing the basis can be achieved by increasing the value of the base. In addition, decreasing the base can also help re-scale the wavelengths of all dimensions below the training length, while it often needs continual pre-training to adapt the LLMs to long context windows [351]. A recent study [351] has empirically compared these two base modification methods, and shown that decreasing the base demonstrates better extrapolation performance, while increasing the base performs better within the training length.

• Basis truncation. Similar to the base modification, the truncation of the basis also concentrates on dealing with the singular dimensions with wavelengths exceeding the training length [944]. According to the definition λi = 2π/θi in Equation 5, the dimension with a large wavelength λi has a small basis θi accordingly. Based on this observation, this approach first defines a basis range [a, c]. Given the basis range, the value of basis is modified according to the following ways: (1) when θi ≥ c, the value is retained, (2) when θi ≤ a, the value is set to zero, and (3) when a < θi < c, the value is truncated to a fixed small value. Via basis truncation, the out-of-distribution rotation angles can be avoided at larger position indices. However, this approach does not perform very well at long context tasks [944].

## Links

- Topic: [Transformer architecture](/topics/transformer.md)
- Parent section: [9.1 Long Context Modeling](/papers/llm-survey/9-1-long-context-modeling.md)
- Previous section: [9.1 Long Context Modeling](/papers/llm-survey/9-1-long-context-modeling.md)
- Next section: [9.1.2 Adapting Context Window](/papers/llm-survey/9-1-2-adapting-context-window.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

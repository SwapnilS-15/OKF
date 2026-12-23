---
type: Paper Section
title: "4.2.2 Detailed Configuration (part 3 of 3)"
description: "LLM Survey, 4 PRE-TRAINING › 4.2 Architecture › 4.2.2 Detailed Configuration (part 3 of 3), pp. 25–26."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["4 PRE-TRAINING", "4.2 Architecture", "4.2.2 Detailed Configuration"]
pages: [25, 26]
part: [3, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=25"
    title: "A Survey of Large Language Models, pp. 25–26"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.2.2 Detailed Configuration (part 3 of 3)

*A Survey of Large Language Models › 4 PRE-TRAINING › 4.2 Architecture › 4.2.2 Detailed Configuration · pp. 25–26*

[p. 25]

**Attention.** Attention mechanism is a critical component of Transformer. It allows the tokens across the sequence to interact with each other and compute the representations of the input and output sequence.

• Full attention. In the vanilla Transformer [22], the attention mechanism is conducted in a pairwise way, considering the relations between all token pairs in a sequence. It adopts scaled dot-product attention, in which the hidden states are mapped into queries, keys, and values. Additionally, Transformer uses multi-head attention instead of single attention, projecting the queries, keys, and values with different projections in different heads. The concatenation of the output of each head is taken as the final output.

• Sparse attention. A crucial challenge of full attention is the quadratic computational complexity, which becomes a burden when dealing with long sequences. Therefore, various efficient Transformer variants are proposed to reduce the computational complexity of the attention mechanism [297, 298]. For instance, locally banded sparse attention (i.e., Factorized Attention [299] has been adopted in GPT-3 [55]. Instead of the whole sequence, each query can only attend to a subset of tokens based on the positions.

• Multi-query/grouped-query attention. Multi-query attention refers to the attention variant where different heads share the same linear transformation matrices on the keys and values [300]. It achieves higher inference speed with only a minor sacrifice in model quality. Representative models with multi-query attention include PaLM [56] and StarCoder [98]. To make a trade-off between multi-query attention and multi-head attention, grouped-query attention (GQA) [301] has been explored. In GQA, heads are assigned into different groups, and those heads that belong to the same group will share the same transformation matrices. Specially, GQA has been adopted and empirically tested in the recently released LLaMA 2 model [99].

• FlashAttention. Different from most existing approximate attention methods that trade-off model quality to improve the computing efficiency, FlashAttention [302] proposes to optimize the speed and memory consumption of attention modules on GPUs from an IO-aware perspective. There exist different levels of memory on modern GPUs, e.g., SRAM with a fast IO and HBM with a relatively slow IO. FlashAttention organizes the input into blocks and introduces necessary recomputation, both to make better use of the fast memory SRAM. Implemented as a fused kernel in CUDA, FlashAttention has been integrated into PyTorch [211], DeepSpeed [74], and Megatron-LM [75]. The updated version FlashAttention-2 [303] further optimizes the work partitioning of GPU thread blocks and warps, leading to around 2× speedup when compared to the original FlashAttention.

• PagedAttention. It has been observed when LLM are deployed on servers, GPU memory is largely occupied by cached attention key and value tensors (called KV cache). The major reason is that the input lengths are often varied, leading to fragmentation and over-reservation issues. Inspired by the classic paging technique in operating systems, PagedAttention has been proposed to improve the memory efficiency and throughput of deployed LLMs [304]. In detail, PagedAttention partitions each sequence into subsequences, and the corresponding KV caches of these subsequences are allocated into non-contiguous physical blocks. The paging technique increases the GPU utilization and enables efficient memory sharing in parallel sampling.

To put all these discussions together, we summarize the

[p. 26]

suggestions from existing literature for detailed configuration. For stronger generalization and training stability, it is suggested to choose the pre RMSNorm for layer normalization, and SwiGLU or GeGLU as the activation function. In addition, LN may not be used immediately after embedding layers, which is likely to incur performance degradation. As for position embeddings, RoPE or ALiBi is a better choice since it performs better on long sequences.

## Links

- Previous part: [4.2.2 Detailed Configuration (part 2)](/papers/llm-survey/4-2-2-detailed-configuration-part-2.md)
- Next section: [4.2.3 Pre-training Tasks](/papers/llm-survey/4-2-3-pre-training-tasks.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

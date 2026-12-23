---
type: Paper Section
title: "9.4.2 System-level Optimization (part 2 of 3)"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.4 Analysis and Optimization for Model Inference › 9.4.2 System-level Optimization (part 2 of 3), p. 84."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.4 Analysis and Optimization for Model Inference", "9.4.2 System-level Optimization"]
pages: [84, 84]
part: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=84"
    title: "A Survey of Large Language Models, p. 84"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.4.2 System-level Optimization (part 2 of 3)

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.4 Analysis and Optimization for Model Inference › 9.4.2 System-level Optimization · p. 84*

[p. 84]

```
Equations            Computation     Data transfer            Arithmetic intensity
                                                               
                                                                     
➀ q, k, v = XWQKV    6BH2            O(BH + H2 )
                                                              O  H + 1 1 B
➁ q, k = RoPE(q, k)  6BH             O(BH)                    O(1)
➂ K,V = Cache(k, v)  -               O(BT ND) or O(BND)       -
                                                                  1+ 1
                                                               
                                                                       
➃ o = Attn(q, K,V )  4BT ND + 4BT N O(BT N + BT ND + BND) O      1+ 1 D
                                                                   D + 1 T
                                                               
                                                                     
➄ X = oWO            2BH2            O(BH + H2 )              O
                                                                 H + 1 1 B
                                                               
                                                                    
➅ X = Add&Norm(X) 5BH                O(BH + H)                O  1+ 1
                                                                   B
                                                                        
                                                               
➆ g, u = X[WG,WU ]   4BHH'           O(BH + BH' + HH' )       O  H + 1 1 1
                                                                    H' + 1
                                                                       B
                     2BH'            O(BH'
➇ d = Swish(g) · u                         )                  O(1)
                                                               
                                                                        
➈ X = dWD            2BHH'           O(BH + BH' + HH' )       O  H + 1 1 1
                                                                    H' + 1 B
                                                               
                                                                    
➉ X = Add&Norm(X) 5BH                O(BH + H)                O  1+ 1 B
```

enhancing the arithmetic intensity. In this part, we will introduce several system-level optimization methods to achieve the reduction in data transfer.

**FlashAttention and Flash-Decoding.** The FlashAttention method discussed in Section 9.3.3 can also be applied at the prefill stage, as it reduces data transfer operations and effectively increases arithmetic intensity. However, this optimization technique is not directly applicable during the decoding stage, where only the current query vector needs to be computed with the KV cache matrices. To further optimize the decoding process, Flash-Decoding [985] has been proposed based on FlashAttention, particularly for long sequences, which shares a similar idea with sequence parallelism. Specifically, Flash-Decoding splits the KV cache into smaller chunks, allowing the computation of the query vector with these chunks in parallel, thereby improving the decoding efficiency.

**PagedAttention.** PagedAttention [304] focuses on optimizing KV cache and attention computation, significantly reducing data transfer operations in these two aspects. In KV cache concatenation, traditional methods often need to allo-

cate new GPU memory for each concatenation, copying the original KV cache and the new hidden states into the newly allocated memory. This process leads to repeated memory read-write operations and substantial memory fragmentation. PagedAttention addresses this issue by introducing a memory paging management method, preallocating several blocks of memory for future KV caches, which can largely reduce the memory allocation operations during concatenation. Additionally, PagedAttention optimizes the attention computation by increasing the parallelism. It uses operator fusion to parallelize the computation of the query vector with multiple KV cache chunk, thereby enhancing the computational efficiency.

**Batch Management Optimization.** Batch management optimization aims to increase the batch size during the decoding stage to enhance arithmetic intensity. A representative method is continuous batching, proposed by vLLM [304]. Unlike traditional fixed-length batch processing, this technique breaks down each request into a prefill iteration and several single-step decoding iterations, and continuous batching further employ heuristic algorithms to select requests for prefill or single-step decoding iteration. This

## Links

- Previous part: [9.4.2 System-level Optimization (part 1)](/papers/llm-survey/9-4-2-system-level-optimization-part-1.md)
- Continues in: [9.4.2 System-level Optimization (part 3)](/papers/llm-survey/9-4-2-system-level-optimization-part-3.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

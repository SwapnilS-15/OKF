---
type: Paper Section
title: "4.2.2 Detailed Configuration (part 2 of 3)"
description: "LLM Survey, 4 PRE-TRAINING › 4.2 Architecture › 4.2.2 Detailed Configuration (part 2 of 3), pp. 24–25."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["4 PRE-TRAINING", "4.2 Architecture", "4.2.2 Detailed Configuration"]
pages: [24, 25]
part: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=24"
    title: "A Survey of Large Language Models, pp. 24–25"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.2.2 Detailed Configuration (part 2 of 3)

*A Survey of Large Language Models › 4 PRE-TRAINING › 4.2 Architecture › 4.2.2 Detailed Configuration · pp. 24–25*

[p. 24]

• Pre-LN. Different from post-LN, pre-LN [287] is applied before each sub-layer, and an additional LN is placed before the final prediction. Compared with post-LN, the Transformers with pre-LN are more stable in training. However, it performs worse than the variants with post-LN [288]. Despite the decreasing performance, most LLMs still adopt pre-LN due to the training stability. However, one exception is that pre-LN has been found unstable in GLM when training models more than 100B parameters [93].

• Sandwich-LN. Based on pre-LN, Sandwich-LN [274] adds extra LN before the residual connections to avoid the value explosion issues in Transformer layer outputs. However, it has been found that Sandwich-LN sometimes fails to stabilize the training of LLMs and may lead to the collapse of training [93].

**Activation Functions.** To obtain good performance, activation functions also need to be properly set in feed-forward networks. In existing LLMs, GeLU activations [289] are widely used. Specially, in the latest LLMs (e.g., PaLM and LaMDA), variants of GLU activation [281, 290] have also been utilized, especially the SwiGLU and GeGLU variants, which often achieve better performance in practice [285]. However, compared with GeLU, they require extra parameters (about 50%) in the feed-forward networks [291].

**Position Embeddings.** Since the self-attention modules in Transformer are permutation equivariant, position embeddings (PE) are employed to inject absolute or relative position information for modeling sequences.

• Absolute position embedding. In the vanilla Transformer [22], absolute position embeddings are employed. At the bottoms of the encoder and the decoder, the absolute positional embeddings are added to the input embeddings. There are two variants of absolute position embeddings proposed in the vanilla Transformer [22], i.e., sinusoidal and

[p. 25]

learned position embeddings, where the latter is commonly used in existing pre-trained language models.

• Relative position embedding. Unlike absolute position embeddings, relative positional embeddings are generated according to the offsets between keys and queries [292]. A popular variant of relative PE was introduced in Transformer-XL [293, 294]. The calculation of attention scores between keys and queries has been modified to introduce learnable embeddings corresponding to relative positions. T5 [82] further simplified relative positional embeddings, which was subsequently adopted by Gopher [64]. Specifically, it adds learnable scalars to the attention scores, where the scalars are calculated based on the distances between the positions of the query and the key. Compared with the absolute PE, Transformers with relative position embedding can generalize to sequences longer than those sequences for training, i.e., extrapolation [283].

• Rotary position embedding. Rotary position embedding (RoPE) [282] sets specific rotatory matrices based on the absolute position of each key or query. The scores between keys and queries can be computed with relative position information (Table 7). RoPE combines each consecutive pair of elements in query and key vectors as a dimension, so there are d/2 dimensions for an original d-length embedding. For each dimension i ∈ {1, . . . , d/2}, the pair of involved elements will rotate based on the rotation angle t · θi, where t denotes the position index and θi is the basis in the dimension. Following sinusoidal position embeddings [22], RoPE defines the basis θi as an exponentiation of the base b (set to 10000 by default):

Furthermore, a recent study [295] defines the distance required to rotate one cycle (2π) for each dimension as wavelength:

Due to the excellent performance and the long-term decay property, RoPE is widely adopted in the latest LLMs, e.g., PaLM [56] and LLaMA [57]. Based on RoPE, xPos [296] further improves the translation invariance and length extrapolation of Transformer. At each dimension of the rotation angle vector, xPos adds a special exponential decay that is smaller when the basis is larger. It can alleviate the unstable phenomenon during training as the distance increases.

• ALiBi. ALiBi [283] is proposed to improve the extrapolation of Transformer. Similar to relative position embedding, it biases attention scores with a penalty based on the distances between keys and queries. Different from the relative positional embedding methods like T5 [82], the penalty scores in ALiBi are pre-defined without any trainable parameters. Empirical results in [283] have shown that ALiBi has a better extrapolation performance on sequences that are longer than those for training than several popular position embedding methods such as sinusoidal PE [22], RoPE [282], and T5 bias [82]. In addition, it has been shown that ALiBi can also improve training stability in BLOOM [78].

## Links

- Previous part: [4.2.2 Detailed Configuration (part 1)](/papers/llm-survey/4-2-2-detailed-configuration-part-1.md)
- Continues in: [4.2.2 Detailed Configuration (part 3)](/papers/llm-survey/4-2-2-detailed-configuration-part-3.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

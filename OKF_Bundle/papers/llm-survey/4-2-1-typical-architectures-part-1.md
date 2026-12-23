---
type: Paper Section
title: "4.2.1 Typical Architectures (part 1 of 3)"
description: "LLM Survey, 4 PRE-TRAINING › 4.2 Architecture › 4.2.1 Typical Architectures (part 1 of 3), p. 22."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["4 PRE-TRAINING", "4.2 Architecture", "4.2.1 Typical Architectures"]
pages: [22, 22]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=22"
    title: "A Survey of Large Language Models, p. 22"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.2.1 Typical Architectures (part 1 of 3)

*A Survey of Large Language Models › 4 PRE-TRAINING › 4.2 Architecture › 4.2.1 Typical Architectures · p. 22*

[p. 22]

Due to the excellent parallelizability and capacity, the Transformer architecture [22] has become the de facto backbone to develop various LLMs, making it possible to scale language models to hundreds or thousands of billions of parameters. In general, the mainstream architectures of existing LLMs can be roughly categorized into three major types, namely encoder-decoder, causal decoder, and prefix decoder, as shown in Figure 9.

**Encoder-decoder Architecture.** The vanilla Transformer model is built on the encoder-decoder architecture [22], which consists of two stacks of Transformer blocks as the encoder and decoder, respectively. The encoder adopts stacked multi-head self-attention layers to encode the input sequence for generating its latent representations, while the decoder performs cross-attention on these representations and autoregressively generates the target sequence. Encoder-decoder PLMs (e.g., T5 [82] and BART [24]) have shown effectiveness on a variety of NLP tasks. So far, there are only a small number of LLMs that are built based on the encoder-decoder architecture, e.g., Flan-T5 [69]. We leave a detailed discussion about the architecture selection in Section 4.2.5.

**Causal Decoder Architecture.** The causal decoder architecture incorporates the unidirectional attention mask, to guarantee that each input token can only attend to the past tokens and itself. The input and output tokens are processed in the same fashion through the decoder. As representative language models of this architecture, the GPT-series models [26, 55, 122] are developed based on the causal-decoder architecture. In particular, GPT-3 [55] has successfully demonstrated the effectiveness of this architecture, also showing an amazing in-context learning capability of LLMs. Interestingly, GPT-1 [122] and GPT-2 [26] do not exhibit such superior abilities as those in GPT-3, and it seems that scaling plays an important role in increasing the model capacity of this model architecture. So far, the causal decoders have been widely adopted as the architecture of LLMs by various existing LLMs, such as OPT [90], BLOOM [78], and Gopher [64]. Note that both the causal decoder and prefix decoder discussed next belong to decoder-only architectures. When mentioning “decoderonly architecture”, it mainly refers to the causal decoder architecture in existing literature, unless specified.

**Prefix Decoder Architecture.** The prefix decoder architecture (a.k.a., non-causal decoder [263]) revises the masking mechanism of causal decoders, to enable performing bidirectional attention over the prefix tokens [264] and unidirectional attention only on generated tokens. In this way, like the encoder-decoder architecture, the prefix decoders can bidirectionally encode the prefix sequence and autoregressively predict the output tokens one by one, where the same parameters are shared during encoding and decoding. Instead of pre-training from scratch, a practical suggestion is to continually train causal decoders and then convert them into prefix decoders for accelerating convergence [29],

e.g., U-PaLM [118] is derived from PaLM [56]. Existing representative LLMs based on prefix decoders include GLM-130B [93] and U-PaLM [118].

**Mixture-of-Experts.** For the above three types of architectures, we can further extend them via the mixture-of-experts (MoE) scaling, in which a subset of neural network weights for each input are sparsely activated, e.g., Switch Transformer [25] and GLaM [112]. The major merit is that MoE is a flexible way to scale up the model parameter while maintaining a constant computational cost [25]. It has been shown that substantial performance improvement can be observed by increasing either the number of experts or the total parameter size [265]. Despite the merits, training large MoE models may suffer from instability issues due to the complex, hard-switching nature of the routing operation. To enhance the training stability of MoE-based language models, techniques such as selectively using high-precision tensors in the routing module or initializing the model with a smaller range have been introduced [25]. More recently, there is widespread speculation that GPT-4 has been developed based on the MoE architecture, but without official verification.

## Links

- Topic: [PaLM](/topics/palm.md)
- Topic: [Transformer architecture](/topics/transformer.md)
- Continues in: [4.2.1 Typical Architectures (part 2)](/papers/llm-survey/4-2-1-typical-architectures-part-2.md)
- Parent section: [4.2 Architecture](/papers/llm-survey/4-2-architecture.md)
- Previous section: [4.2 Architecture](/papers/llm-survey/4-2-architecture.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

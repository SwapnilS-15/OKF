---
type: Paper Section
title: "4.2.1 Typical Architectures (part 2 of 3)"
description: "LLM Survey, 4 PRE-TRAINING › 4.2 Architecture › 4.2.1 Typical Architectures (part 2 of 3), pp. 22–23."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["4 PRE-TRAINING", "4.2 Architecture", "4.2.1 Typical Architectures"]
pages: [22, 23]
part: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=22"
    title: "A Survey of Large Language Models, pp. 22–23"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.2.1 Typical Architectures (part 2 of 3)

*A Survey of Large Language Models › 4 PRE-TRAINING › 4.2 Architecture › 4.2.1 Typical Architectures · pp. 22–23*

[p. 22]

**Emergent Architectures.** The conventional Transformer architecture typically suffers from quadratic computational complexity with respect to sequence length, resulting in a high processing cost for dealing with long inputs. To improve efficiency, recent studies aim to devise new architectures for language modeling, most based on parameterized state space models (SSM) [266], which can be viewed as a combination of RNN and CNN. On the one hand, SSM can generate outputs recursively like RNN, meaning that they only need to refer to the single previous state during decoding. It makes the decoding process more efficient as it eliminates the need to revisit all previous states as in conventional Transformers. On the other hand, these models have the capability to encode an entire sequence in parallel like Transformers via convolution computation. Thus, they can benefit from the parallelism of GPUs with techniques such as Parallel Scan [267, 268], FFT [269, 270], and Chunkwise Recurrent [271]. Despite the high computation efficiency of SSMs, their performance still lags behind Transformer. Thus, several variants of SSM have been proposed, including Mamba [272], RetNet [271], RWKV [273], and Hyena [269].

• Mamba. Mamba [272] aims to selectively filter out or remember information during state update. It replaces the original fixed parameters of SSM layers with functions of the input, selectively filtering out information of the previous state and the current input depending on the current input. Compared with traditional SSMs, Mamba has demonstrated improved text modeling capacities.

• RWKV. RWKV [273] combines the advantages of Transformer and RNN. It employs time-mixing modules, i.e., RNN with gating, and channel-mixing modules that are special feedforward neural networks [273]. Within these modules, token shift, a linear combination of the current and previous token, is used instead of the token representation as the input.

• RetNet. RetNet [271] proposes multi-scale retention

[p. 23]

TABLE 5: Model cards of several selected LLMs with public configuration details. Here, PE denotes position embedding, #L denotes the number of layers, #H denotes the number of attention heads, dmodel denotes the size of hidden states, and MCL denotes the maximum context length during training.

| Model | Category | Size | Normalization | PE | Activation | Bias | #L | #H | dmodel | MCL |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GPT3 [55] | Causal decoder | 175B | Pre LayerNorm | Learned | GeLU | ✓ | 96 | 96 | 12288 | 2048 |
| PanGU- α [84] | Causal decoder | 207B | Pre LayerNorm | Learned | GeLU | ✓ | 64 | 128 | 16384 | 1024 |
| OPT [90] | Causal decoder | 175B | Pre LayerNorm | Learned | ReLU | ✓ | 96 | 96 | 12288 | 2048 |
| PaLM [56] | Causal decoder | 540B | Pre LayerNorm | RoPE | SwiGLU | × | 118 | 48 | 18432 | 2048 |
| BLOOM [78] | Causal decoder | 176B | Pre LayerNorm | ALiBi | GeLU | ✓ | 70 | 112 | 14336 | 2048 |
| MT-NLG [113] | Causal decoder | 530B | - | - | - | - | 105 | 128 | 20480 | 2048 |
| Gopher [64] | Causal decoder | 280B | Pre RMSNorm | Relative | - | - | 80 | 128 | 16384 | 2048 |
| Chinchilla [34] | Causal decoder | 70B | Pre RMSNorm | Relative | - | - | 80 | 64 | 8192 | - |
| Galactica [35] | Causal decoder | 120B | Pre LayerNorm | Learned | GeLU | × | 96 | 80 | 10240 | 2048 |
| LaMDA [68] | Causal decoder | 137B | - | Relative | GeGLU | - | 64 | 128 | 8192 | - |
| Jurassic-1 [107] | Causal decoder | 178B | Pre LayerNorm | Learned | GeLU | ✓ | 76 | 96 | 13824 | 2048 |
| LLaMA [57] | Causal decoder | 65B | Pre RMSNorm | RoPE | SwiGLU | × | 80 | 64 | 8192 | 2048 |
| LLaMA 2 [99] | Causal decoder | 70B | Pre RMSNorm | RoPE | SwiGLU | × | 80 | 64 | 8192 | 4096 |
| Falcon [171] | Causal decoder | 40B | Pre LayerNorm | RoPE | GeLU | × | 60 | 64 | 8192 | 2048 |
| GLM-130B [93] | Prefix decoder | 130B | Post DeepNorm | RoPE | GeGLU | ✓ | 70 | 96 | 12288 | 2048 |
| T5 [82] | Encoder-decoder | 11B | Pre RMSNorm | Relative | ReLU | × | 24 | 128 | 1024 | 512 |

Causal Decoder        Prefix Decoder        Encoder-Decoder
A
A
A
Encoder
Survey
Survey
Survey
Decoder
Decoder
of
of
of
Large
Large
Large
Decoder
Language
Language
Language
Models
Models
Models
A    Survey     of     Large Language Models        A    Survey     of     Large Language Models        A    Survey     of     Large Language Models
Encoder     Decoder
Decoder        Decoder

Fig. 9: A comparison of the attention patterns in three mainstream architectures. Here, the blue, green, yellow and grey rounded rectangles indicate the attention between prefix tokens, attention between prefix and target tokens, attention between target tokens, and masked attention respectively.

## Links

- Topic: [GPT-3](/topics/gpt-3.md)
- Topic: [LLaMA](/topics/llama.md)
- Topic: [PaLM](/topics/palm.md)
- Topic: [Transformer architecture](/topics/transformer.md)
- Previous part: [4.2.1 Typical Architectures (part 1)](/papers/llm-survey/4-2-1-typical-architectures-part-1.md)
- Continues in: [4.2.1 Typical Architectures (part 3)](/papers/llm-survey/4-2-1-typical-architectures-part-3.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

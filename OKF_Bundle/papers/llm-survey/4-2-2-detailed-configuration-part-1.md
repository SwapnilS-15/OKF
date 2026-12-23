---
type: Paper Section
title: "4.2.2 Detailed Configuration (part 1 of 3)"
description: "LLM Survey, 4 PRE-TRAINING › 4.2 Architecture › 4.2.2 Detailed Configuration (part 1 of 3), pp. 23–24."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["4 PRE-TRAINING", "4.2 Architecture", "4.2.2 Detailed Configuration"]
pages: [23, 24]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=23"
    title: "A Survey of Large Language Models, pp. 23–24"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.2.2 Detailed Configuration (part 1 of 3)

*A Survey of Large Language Models › 4 PRE-TRAINING › 4.2 Architecture › 4.2.2 Detailed Configuration · pp. 23–24*

[p. 23]

Since the launch of Transformer [22], various improvements have been proposed to enhance its training stability, performance, and computational efficiency. In this part, we will discuss the corresponding configurations for four major parts of the Transformer, including normalization, position embeddings, activation functions, and attention and bias. To make this survey more self-contained, we present the detailed formulations for these configurations in Table 7.

[p. 24]

TABLE 7: Detailed formulations for the network configurations. Here, Sublayer denotes a FFN or a self-attention module in a Transformer layer, d denotes the size of hidden states, pi denotes position embedding at position i, Aij denotes the attention score between a query and a key, ri−j denotes a learnable scalar based on the offset between the query and the key, and RΘ,t denotes a rotary matrix with rotation degree t · Θ.

```
    Configuration             Method          Equation
                           Post Norm [22]     Norm(x+Sublayer(x))
Normalization position     Pre Norm [26]      x + Sublayer(Norm(x))
                        Sandwich Norm [274]   x + Norm(Sublayer(Norm(x)))
                          LayerNorm [275]     x-µ σ · γ + β, µ = 1 d Pd i=1 xi, σ = q1 d Pd i=1(xi - µ))2
 Normalization method
                          RMSNorm [276]       RMS(x) x · γ, RMS(x) = q1 d Pd i=1 x 2 i
                          DeepNorm [277]      LayerNorm(α · x + Sublayer(x))
                            ReLU [278]        ReLU(x) = max(x, 0)
                                                                         √                       2
                            GeLU [279]        GeLU(x) = 0.5x ⊗ [1 + erf(x/ 2)], erf(x) = √2 R x e-t dt
  Activation function                                                                     π 0
                            Swish [280]       Swish(x) = x ⊗ sigmoid(x)
                           SwiGLU [281]       SwiGLU(x1, x2) = Swish(x1) ⊗ x2
                            GeGLU [281]       GeGLU(x1, x2) = GeLU(x1) ⊗ x2
                           Absolute [22]      xi = xi + pi
                                                           T
  Position embedding        Relative [82]     Aij = Wqxix  j WT
                                                              k + ri-j
                                                                     k = (WqxiRΘ,i)(WkxjRΘ,j )   T
                             RoPE [282]       Aij = WqxiRΘ,i-jx  T
                                                                 j WT
                            ALiBi [283]       Aij = Wqxix  T
                                                           j WT
                                                              k - m(i - j)
```

**Normalization Methods.** Training instability is a challenging issue for pre-training LLMs. To alleviate this issue, normalization is a widely adopted strategy to stabilize the training of neural networks. In the vanilla Transformer [22], LayerNorm [275] is employed. Recently, several advanced normalization techniques have been proposed as alternatives to LayerNorm, e.g., RMSNorm, and DeepNorm.

• LayerNorm. In the early research, BatchNorm [284] is a commonly used normalization method. However, it is difficult to deal with sequence data of variable lengths and small-batch data. Thus, LayerNorm [275] is introduced to conduct layerwise normalization. Specifically, the mean and variance over all activations per layer are calculated to recenter and re-scale the activations.

• RMSNorm. To improve the training speed of LayerNorm (LN), RMSNorm [276] is proposed by re-scaling the activations with only the root mean square (RMS) of the summed activations, instead of the mean and variance. Related research has demonstrated its superiority in training speed and performance on Transformer [285]. Representative models that adopt RMSNorm include Gopher [64] and Chinchilla [34].

• DeepNorm. DeepNorm is proposed by Microsoft [277] to stabilize the training of deep Transformers. With Deep-Norm as residual connections, Transformers can be scaled up to 1,000 layers [277], which has shown the advantages of stability and good performance. It has been adopted by GLM-130B [93].

**Normalization Position.** In addition to the normalization method, normalization position also plays a crucial role in the LLMs. There are generally three choices for the normalization position, i.e., post-LN, pre-LN, and sandwich-LN.

• Post-LN. Post-LN is used in the vanilla Transformer [22], which is placed between residual blocks. However, existing work has found that the training of Transformers with post-LN tends to be instable due to the large gradients near the output layer [286]. Thus, post-LN is rarely

employed in existing LLMs except combined with other strategies (e.g., combining post-LN with pre-LN in GLM-130B [93]).

## Links

- Topic: [Transformer architecture](/topics/transformer.md)
- Continues in: [4.2.2 Detailed Configuration (part 2)](/papers/llm-survey/4-2-2-detailed-configuration-part-2.md)
- Parent section: [4.2 Architecture](/papers/llm-survey/4-2-architecture.md)
- Previous section: [4.2.1 Typical Architectures](/papers/llm-survey/4-2-1-typical-architectures-part-3.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

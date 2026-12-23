---
type: Paper Section
title: "4.5.1 Improving performance through co-design. (part 1 of 2)"
description: "Foundation Models report, 4 TECHNOLOGY › 4.5 Systems › 4.5.1 Improving performance through co-design. (part 1 of 2), pp. 97–98."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.5 Systems", "4.5.1 Improving performance through co-design."]
pages: [97, 98]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=97"
    title: "On the Opportunities and Risks of Foundation Models, pp. 97–98"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.5.1 Improving performance through co-design. (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.5 Systems › 4.5.1 Improving performance through co-design. · pp. 97–98*

[p. 97]

Today, training large-scale foundation models [Brown et al. 2020; Rae et al. 2021; NVIDIA and Microsoft 2021; Wang and Komatsuzaki 2021] can often require custom software systems such as Megatron, DeepSpeed, or Mesh Transformer JAX [Shoeybi et al. 2019; Rasley et al. 2020; Wang 2021], built on top of standard frameworks like PyTorch, TensorFlow, and JAX [Paszke et al. 2019; Abadi et al. 2016; Bradbury et al. 2018]. These software systems rely on a number of innovations across the stack to train models efficiently at scale: new parallelization dimensions such as pipeline

[p. 98]

parallelism [Huang et al. 2019; Narayanan et al. 2019] that limit communication while keeping devices busy, state-sharding optimizers to reduce memory usage [Rajbhandari et al. 2020], just-in-time (JIT) compilers to optimize the computation graph [PyTorch 2021], and optimized libraries like cuDNN and NCCL [NVIDIA 2021]. Megatron and DeepSpeed are efficient to a particular scale; for example, Megatron can extract up to 52% of the theoretical peak throughput of modern hardware with approximately 3000 GPUs on a model with a trillion parameters [Narayanan et al. 2021b]. However, scaling to larger models with more GPUs still is challenging, since existing parallelization strategies break down at larger GPU counts. Data parallelism is limited by the batch size [Li et al. 2020e], pipeline parallelism by the number of layers in the model [Huang et al. 2019; Narayanan et al. 2019], and tensor model parallelism by the number of GPUs in a single server [Shoeybi et al. 2019].

While we will continue to realize performance gains from new hardware, growth in the resource requirements of large models far outstrips generational hardware improvements [Brown et al. 2020]. To facilitate the next major leap in model capacity and to democratize the advances in model quality, it will be increasingly critical to co-design training algorithms, models, software, and hardware, because many of the avenues to dramatically increase performance alter the semantics of the training computation. For example, executing operations in lower precision (such as fp16) can help increase throughput on modern hardware (e.g., the V100 and A100 GPUs have dedicated tensor core units for lower-precision matrix multiplication), but also affect the numerics of the optimization procedure [Micikevicius et al. 2017]. Similarly, exploiting weight sparsity can significantly improve training and inference times [Elsen et al. 2020; Gale et al. 2020] by only performing mathematical operations on the non-zeros in the model, but requires different training algorithms [Jayakumar et al. 2021; Evci et al. 2020; Dettmers and Zettlemoyer 2019]. Other examples of co-design include model architectures that map more efficiently to hardware [So et al. 2019; Child et al. 2019; Wang et al. 2020c; Lee-Thorp et al. 2021; Kitaev et al. 2020; Beltagy et al. 2020; Tay et al. 2020; Ren et al. 2021], efficient optimizers [Anil et al. 2020; Shazeer and Stern 2018], novel tokenization alternatives [Xue et al. 2021; Tay et al. 2021], specially architected hardware training platforms [Jouppi et al. 2017; Mudigere et al. 2021; Selene 2021], and distributed parallelization strategies with relaxed weight update semantics [Narayanan et al. 2019, 2021a].

**Case study: efficient knowledge representation.** As a concrete case study of successful co-design, retrieval-based models such as REALM, RAG, ColBERT-QA, and RETRO [Guu et al. 2020; Lewis et al. 2020b; Khattab et al. 2020; Borgeaud et al. 2021] take a different approach to model design than simply increasing the number of model parameters. Instead of trying to accumulate implicit knowledge from ever-larger datasets directly into a DNN model with billions of parameters (like GPT-3), retrieval-based models store knowledge outside the model parameters in the form of text passages, capturing knowledge within the passages with dense vector representations. These models then use scalable top-𝑘 search mechanisms to extract knowledge pertinent to each input, while keeping the DNN model itself small (§4.1.4: modeling-memory). This design improves computational efficiency as well as maintainability of the model in production: for example, developers can update the knowledge of the model just by replacing a text passage, without needing to retrain a large DNN.

Retrieval-based models have achieved promising initial results by leveraging several new cross-functional ideas, including backpropagating the loss through the retriever during training [Guu et al. 2020] (which requires approximating the gradient through a knowledge store consisting of millions of passages) and modeling fine-grained interactions between queries and passages [Khattab and Zaharia 2020; Khattab et al. 2020] (which requires decomposing the computation into vector-level nearest-neighbor search operations). These techniques allow retrieval-based models to be accurate

## Links

- Continues in: [4.5.1 Improving performance through co-design. (part 2)](/papers/foundation-models/4-5-1-improving-performance-through-co-design-part-2.md)
- Parent section: [4.5 Systems](/papers/foundation-models/4-5-systems.md)
- Previous section: [4.5 Systems](/papers/foundation-models/4-5-systems.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)

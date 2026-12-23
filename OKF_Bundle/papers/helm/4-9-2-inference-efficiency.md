---
type: Paper Section
title: "4.9.2 Inference efficiency"
description: "HELM, 4 General metrics › 4.9 Efficiency › 4.9.2 Inference efficiency, pp. 34–35."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["4 General metrics", "4.9 Efficiency", "4.9.2 Inference efficiency"]
pages: [34, 35]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=34"
    title: "Holistic Evaluation of Language Models, pp. 34–35"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.9.2 Inference efficiency

*Holistic Evaluation of Language Models › 4 General metrics › 4.9 Efficiency › 4.9.2 Inference efficiency · pp. 34–35*

[p. 34]

For inference, we would ideally want to do something similar by reporting total emitted CO2 or kWh for each inference request; this is not immediately tractable, however, since the hardware used to serve the requests is not public information. One alternative is to report **per-request runtime**, which is what users using deployed systems experience in their applications. Per-request runtime, however, cannot be used to compare models and model providers due to disparities in how these models are served. For example, two model providers’ deployments can differ on:

• Hardware: both type of accelerator and number of accelerators.

• Software implementations and optimizations.

• Amount of performance variation due to contention, which can lead to requests spending time in queues waiting for resources to become available as opposed to on computation.

These are unfortunately not fundamental to the model itself, and consequently do not allow us to compare models on a level footing, which is the objective of this work. To be able to compare models more fairly, we designed two metrics:

• **Denoised inference runtime.** The runtime using the same hardware and software implementation as the original model provider, but with the noise from performance variation factored out.

• **Idealized inference runtime.** The runtime using uniform optimized hardware and software implementation, allowing for the inference efficiency of models to be directly compared against each other.

We present both of these metrics since we believe both are important: denoised runtimes give us an estimate for how long queries will take for end users using deployed interfaces such as OpenAI’s API in the best case, while idealized runtimes allow models to be more fairly compared and can be used to understand efficiency-capability tradeoffs. We present denoised runtimes for every model, and idealized runtimes for all models with publicly available model architecture information. In practice, we measure idealized runtimes on NVIDIA A100 GPUs using Megatron (Shoeybi et al., 2019), since we believe these are optimized hardware and software stacks (at the time of writing) with features like model parallelism that are needed to serve

[p. 35]

large LMs. Figure 22 shows a visual comparison between these different inference runtime metrics, and also briefly explains how the denoised and idealized runtime metrics can be estimated.

We can also derive idealized energy and idealized emitted CO2 metrics from the idealized runtime, since we control the hardware on which the idealized runtimes are estimated. Note that this cannot be done for the denoised runtimes since we do not know the hardware used by the model provider.

## Links

- Topic: [Efficiency](/topics/efficiency.md)
- Topic: [Model compression and quantization](/topics/model-compression.md)
- Parent section: [4.9 Efficiency](/papers/helm/4-9-efficiency.md)
- Previous section: [4.9.1 Training efficiency](/papers/helm/4-9-1-training-efficiency.md)
- Next section: [5 Targeted evaluations](/papers/helm/5-targeted-evaluations.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)

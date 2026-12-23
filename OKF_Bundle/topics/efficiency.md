---
type: Metric
title: Efficiency
description: The training and inference cost of language models (energy, CO2, runtime), measured in HELM and discussed as an environmental and accessibility concern in the Foundation Models report.
tags: [metric, helm, efficiency, environment, cost]
aliases: [training efficiency, inference efficiency, compute cost, energy, carbon emissions, inference runtime]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/helm/4-9-efficiency.md"
    title: "Holistic Evaluation of Language Models: 4.9 Efficiency (p. 33)"
  - id: s2
    resource: "/papers/helm/4-9-1-training-efficiency.md"
    title: "Holistic Evaluation of Language Models: 4.9.1 Training efficiency (pp. 33–34)"
  - id: s3
    resource: "/papers/helm/4-9-2-inference-efficiency.md"
    title: "Holistic Evaluation of Language Models: 4.9.2 Inference efficiency (pp. 34–35)"
  - id: s4
    resource: "/papers/helm/c-7-efficiency-part-1.md"
    title: "Holistic Evaluation of Language Models: C.7 Efficiency (part 1 of 2) (pp. 137–139)"
  - id: s5
    resource: "/papers/helm/1-2-empirical-findings-part-1.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 1 of 4) (pp. 6–7)"
  - id: s6
    resource: "/papers/foundation-models/5-3-environment-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 5.3 Environment (part 1 of 5) (pp. 140–141)"
  - id: s7
    resource: "/papers/foundation-models/5-3-3-carbon-energy-impacts-should-be-systematically-re.md"
    title: "On the Opportunities and Risks of Foundation Models: 5.3.3 Carbon/energy impacts should be systematically reported. (p. 145)"
  - id: s8
    resource: "/papers/foundation-models/4-5-systems.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.5 Systems (p. 97)"
  - id: s9
    resource: "/papers/llm-survey/9-3-1-estimation-of-training-memory-consumption.md"
    title: "A Survey of Large Language Models: 9.3.1 Estimation of Training Memory Consumption (pp. 81–82)"
  - id: s10
    resource: "/papers/llm-survey/9-4-1-analysis-of-inference-efficiency.md"
    title: "A Survey of Large Language Models: 9.4.1 Analysis of Inference Efficiency (p. 83)"
---

# Efficiency

## Summary

Expensive training and inference make models "less usable and less accessible to wide swaths of users". For example, users may not want to pay 10× more for a 0.1% accuracy gain. [HELM](/papers/helm/overview.md) therefore measures efficiency for both training and inference, covering energy, carbon and wall-clock time ([4.9 Efficiency](/papers/helm/4-9-efficiency.md), p. 33). The [Foundation Models report](/papers/foundation-models/overview.md) frames cost as an environmental issue, and the [LLM survey](/papers/llm-survey/overview.md) covers engineering methods that cut the cost.

## What the papers say

### HELM
- **Training efficiency:** energy (kWh) and CO2 emitted (kg). Creators' reported numbers are used when available; otherwise they are estimated from GPU count, GPU power, training time, PUE and regional carbon intensity. Training runtime is not reported because it depends on how many accelerators were used ([4.9.1 Training efficiency](/papers/helm/4-9-1-training-efficiency.md), pp. 33–34).
- **Inference efficiency:** per-request runtime can't be compared across providers (different hardware, software, queueing). HELM defines two metrics: **denoised inference runtime** (provider's hardware with noise removed) and **idealized inference runtime** (all models on the same hardware and software) ([4.9.2 Inference efficiency](/papers/helm/4-9-2-inference-efficiency.md), p. 34; [C.7](/papers/helm/c-7-efficiency-part-1.md), p. 137).
- **Finding:** there is no strong accuracy–efficiency trade-off across all 30 models. Within a model family, bigger models are more accurate but cost more to train and run ([1.2 Empirical findings](/papers/helm/1-2-empirical-findings-part-1.md), p. 7).

### Foundation Models report
- Training on huge datasets for up to months can mean large carbon emissions. The report proposes a cost-benefit analysis that weighs social and environmental benefits against energy costs, the social cost of carbon and secondary effects. If the costs win, developers should consider more efficient models or not deploying at all ([5.3 Environment](/papers/foundation-models/5-3-environment-part-1.md), p. 140).
- Developers should report computational, energy and carbon costs, e.g. with a Carbon Impact Statement ([5.3.3](/papers/foundation-models/5-3-3-carbon-energy-impacts-should-be-systematically-re.md), p. 145). HELM later uses this section as motivation.
- Systems co-design for performance is covered in [4.5 Systems](/papers/foundation-models/4-5-systems.md) (p. 97).

### A Survey of Large Language Models
- Covers how to make training and inference cheaper: [training memory estimation](/papers/llm-survey/9-3-1-estimation-of-training-memory-consumption.md) (p. 81), [inference efficiency analysis](/papers/llm-survey/9-4-1-analysis-of-inference-efficiency.md) (p. 83), and [model compression](/topics/model-compression.md) such as quantization.

## Related topics
- [Environmental impact](/topics/environmental-impact.md)
- [Model compression](/topics/model-compression.md)
- [Scaling laws](/topics/scaling-laws.md)
- [HELM scenarios and metrics](/topics/helm-scenarios-and-metrics.md)

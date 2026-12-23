---
type: Metric
title: Calibration
description: Whether a model's confidence matches how often it is actually right; measured in HELM with expected calibration error (ECE) and selective classification.
tags: [metric, helm, uncertainty, evaluation]
aliases: [calibration and uncertainty, ECE, expected calibration error, confidence calibration, selective classification]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/helm/4-4-calibration-and-uncertainty.md"
    title: "Holistic Evaluation of Language Models: 4.4 Calibration and uncertainty (pp. 27–28)"
  - id: s2
    resource: "/papers/helm/c-2-calibration-and-uncertainty-part-1.md"
    title: "Holistic Evaluation of Language Models: C.2 Calibration and uncertainty (part 1 of 2) (pp. 131–133)"
  - id: s3
    resource: "/papers/helm/1-2-empirical-findings-part-1.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 1 of 4) (pp. 6–7)"
  - id: s4
    resource: "/papers/gpt-4-technical-report/5-limitations.md"
    title: "GPT-4 Technical Report: 5 Limitations (pp. 10–11)"
  - id: s5
    resource: "/papers/gpt-4-technical-report/6-risks-mitigations-part-1.md"
    title: "GPT-4 Technical Report: 6 Risks & mitigations (part 1 of 2) (pp. 11–13)"
  - id: s6
    resource: "/papers/sparks-of-agi/10-2-on-the-path-to-more-general-artificial-intelligenc-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 10.2 On the path to more general artificial intelligence (part 1 of 2) (p. 93)"
---

# Calibration

## Summary

A calibrated model's stated confidence matches its real accuracy. If it says 80%, it is right about 80% of the time. HELM argues models must be "simultaneously accurate … and able to express their uncertainty", especially in high-stakes settings. Then, when the model is unsure, a system can hand the task to a human instead (selective classification) ([4.4 Calibration and uncertainty](/papers/helm/4-4-calibration-and-uncertainty.md), pp. 27–28).

## What the papers say

### HELM
- **How it is measured:** expected calibration error (ECE) groups predictions into bins by confidence (10 bins in practice) and averages the gap between confidence and accuracy per bin. **Selective classification accuracy** is the accuracy on the C% of examples the model is most confident about (Figure 17, p. 28; details in [C.2](/papers/helm/c-2-calibration-and-uncertainty-part-1.md), p. 131).
- **Finding:** the link between accuracy and calibration depends on the scenario and adaptation. On HellaSwag, improving accuracy worsens calibration; on OpenBookQA it improves it ([1.2 Empirical findings](/papers/helm/1-2-empirical-findings-part-1.md), p. 6).
- **Information retrieval** in HELM needs the model to produce calibrated probabilities, because each passage is scored with a separate request (p. 7).

### GPT-4 Technical Report
- The **pre-trained** GPT-4 is highly calibrated: its confidence generally matches the probability of being correct (ECE 0.007 on an MMLU subset). After **post-training** (RLHF/PPO), calibration is much worse (ECE 0.074) ([5 Limitations](/papers/gpt-4-technical-report/5-limitations.md), pp. 10–11; Figure 8 in [6 Risks & mitigations](/papers/gpt-4-technical-report/6-risks-mitigations-part-1.md), p. 12).
- GPT-4 "can also be confidently wrong in its predictions, not taking care to double-check work when it's likely to make a mistake" ([5 Limitations](/papers/gpt-4-technical-report/5-limitations.md), p. 10).

### Sparks of AGI
- "Confidence calibration" heads the list of what GPT-4 needs for more general intelligence. The model has trouble knowing when to be confident and when it is guessing, which shows up as [hallucination](/topics/hallucination.md) ([10.2](/papers/sparks-of-agi/10-2-on-the-path-to-more-general-artificial-intelligenc-part-1.md), p. 93).

## Related topics
- [HELM scenarios and metrics](/topics/helm-scenarios-and-metrics.md)
- [Hallucination](/topics/hallucination.md)
- [Overreliance](/topics/overreliance.md)
- [RLHF](/topics/rlhf.md)

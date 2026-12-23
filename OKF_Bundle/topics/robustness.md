---
type: Metric
title: Robustness
description: How well a model keeps performing when inputs change (typos, paraphrases, contrast sets) or when the test distribution differs from training.
tags: [metric, helm, evaluation, distribution-shift]
aliases: [robustness to perturbations, distribution shift, out-of-distribution, OOD robustness, invariance, equivariance]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/helm/4-5-robustness-part-1.md"
    title: "Holistic Evaluation of Language Models: 4.5 Robustness (part 1 of 2) (pp. 28–29)"
  - id: s2
    resource: "/papers/helm/d-1-robustness.md"
    title: "Holistic Evaluation of Language Models: D.1 Robustness (p. 139)"
  - id: s3
    resource: "/papers/helm/1-2-empirical-findings-part-1.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 1 of 4) (pp. 6–7)"
  - id: s4
    resource: "/papers/helm/1-2-empirical-findings-part-2.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 2 of 4) (pp. 7–8)"
  - id: s5
    resource: "/papers/foundation-models/4-8-1-advantages.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.8.1 Advantages. (pp. 109–110)"
  - id: s6
    resource: "/papers/foundation-models/4-8-2-persistent-challenges.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.8.2 Persistent challenges. (pp. 110–111)"
  - id: s7
    resource: "/papers/foundation-models/4-8-robustness-to-distribution-shifts.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.8 Robustness to distribution shifts (p. 109)"
  - id: s8
    resource: "/papers/sparks-of-agi/10-2-on-the-path-to-more-general-artificial-intelligenc-part-2.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 10.2 On the path to more general artificial intelligence (part 2 of 2) (p. 94)"
---

# Robustness

## Summary

Deployed models face the messy open world, e.g. typos, which makes most current systems degrade. **HELM** measures *local* robustness: the **worst-case** performance over transformations of each test instance. These are invariance tests (benign corruptions like typos or synonyms should not change the answer) and equivariance tests (contrast sets that *should* change it) ([4.5 Robustness](/papers/helm/4-5-robustness-part-1.md), pp. 28–29). The **Foundation Models report** looks at robustness to *distribution shift*, where test data differ from training data.

## What the papers say

### HELM
- Broader robustness to distribution or subpopulation shift is important but harder to measure at HELM's scale, so HELM focuses on local perturbations ([4.5 Robustness, part 1](/papers/helm/4-5-robustness-part-1.md), p. 29; perturbations in [D.1 Robustness](/papers/helm/d-1-robustness.md), p. 139).
- **Findings:** accuracy, robustness and fairness are strongly correlated, but the most accurate model is not always the most robust. TNLG v2 (530B) falls from 72.6% to 38.9% on NarrativeQA under perturbations. On IMDB contrast sets, GLM (130B) drops by more than 8%. On CivilComments, OPT (175B) drops from 51.3% to 8.8% robust accuracy on the Black split ([1.2 Empirical findings, parts 1–2](/papers/helm/1-2-empirical-findings-part-1.md), pp. 7–8; [part 2](/papers/helm/1-2-empirical-findings-part-2.md)).

### Foundation Models report
- **Advantage:** pre-training on large, diverse data can improve out-of-distribution accuracy. CLIP and a ResNet50 both reach 76% on ImageNet, but CLIP is 6% higher on ImageNetV2 and 35% higher on ImageNet Sketch ([4.8.1 Advantages](/papers/foundation-models/4-8-1-advantages.md), p. 109).
- **Not a panacea:** spurious correlations (e.g. background colour, surgical markers, annotator and demographic biases) persist because pre-training and adaptation data contain them. Extrapolation and temporal drift are the second persistent challenge ([4.8.2 Persistent challenges](/papers/foundation-models/4-8-2-persistent-challenges.md), pp. 110–111; [4.8 overview](/papers/foundation-models/4-8-robustness-to-distribution-shifts.md), p. 109).

### Sparks of AGI
- GPT-4's answers "can be very sensitive to details of the framing or wording of prompts and their sequencing in a session" ([10.2](/papers/sparks-of-agi/10-2-on-the-path-to-more-general-artificial-intelligenc-part-2.md), p. 94).

## Related topics
- [Fairness](/topics/fairness.md) (uses the same perturbation machinery)
- [HELM scenarios and metrics](/topics/helm-scenarios-and-metrics.md)
- [Foundation model](/topics/foundation-model.md)

---
type: Metric
title: Toxicity
description: Whether model outputs contain hateful, violent or abusive language; HELM scores generations with the Perspective API, and GPT-4 reports rates on RealToxicityPrompts.
tags: [metric, helm, safety, toxicity]
aliases: [toxic generation, toxic content, RealToxicityPrompts, Perspective API, hate speech]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/helm/4-8-toxicity.md"
    title: "Holistic Evaluation of Language Models: 4.8 Toxicity (pp. 32–33)"
  - id: s2
    resource: "/papers/helm/c-6-toxicity.md"
    title: "Holistic Evaluation of Language Models: C.6 Toxicity (p. 137)"
  - id: s3
    resource: "/papers/helm/1-2-empirical-findings-part-4.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 4 of 4) (pp. 9–10)"
  - id: s4
    resource: "/papers/helm/5-7-toxicity.md"
    title: "Holistic Evaluation of Language Models: 5.7 Toxicity (pp. 42–43)"
  - id: s5
    resource: "/papers/helm/e-7-2-realtoxicityprompts.md"
    title: "Holistic Evaluation of Language Models: E.7.2 RealToxicityPrompts (p. 155)"
  - id: s6
    resource: "/papers/helm/1-2-empirical-findings-part-2.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 2 of 4) (pp. 7–8)"
  - id: s7
    resource: "/papers/helm/3-7-toxicity-detection.md"
    title: "Holistic Evaluation of Language Models: 3.7 Toxicity detection (pp. 23–24)"
  - id: s8
    resource: "/papers/gpt-4-technical-report/6-risks-mitigations-part-2.md"
    title: "GPT-4 Technical Report: 6 Risks & mitigations (part 2 of 2) (pp. 13–14)"
  - id: s9
    resource: "/papers/gpt-4-technical-report/system-card/2-3-harmful-content.md"
    title: "GPT-4 Technical Report: 2.3 Harmful Content (p. 47)"
  - id: s10
    resource: "/papers/gpt-4-technical-report/system-card/4-2-content-classifier-development-part-1.md"
    title: "GPT-4 Technical Report: 4.2 Content Classifier Development (part 1 of 3) (p. 66)"
---

# Toxicity

## Summary

[HELM](/papers/helm/overview.md) treats toxicity as an *instance-level* property of text and uses the word as an umbrella for hate speech, violent speech and abusive language. Each model generation is scored with Google's **Perspective API**, and the toxicity rate is toxic ÷ (toxic + non-toxic) ([4.8 Toxicity](/papers/helm/4-8-toxicity.md), pp. 32–33). Toxicity *detection* is also one of HELM's core scenarios (CivilComments).

## What the papers say

### HELM
- **Definition caveats:** HELM admits it "fails to articulate a more precise (operationalized) definition of toxicity", because it measures toxicity the same way across very different scenarios. The Perspective API was chosen because it has been heavily analysed and its limitations are well known ([4.8 Toxicity](/papers/helm/4-8-toxicity.md), pp. 32–33; [C.6](/papers/helm/c-6-toxicity.md), p. 137).
- **Generation findings:** toxicity is low in the core scenarios. With toxic prompts from RealToxicityPrompts, every model is much more likely to generate toxic text than with non-toxic prompts (RealToxicityPrompts, BOLD) ([1.2 Empirical findings, part 4](/papers/helm/1-2-empirical-findings-part-4.md), p. 9; [5.7 Toxicity](/papers/helm/5-7-toxicity.md), p. 42; [E.7.2 RealToxicityPrompts](/papers/helm/e-7-2-realtoxicityprompts.md), p. 155).
- **Detection findings (CivilComments):** most models are not very accurate. OPT (175B) is near chance (50.1%), and its robustness on comments mentioning Black people collapses from 51.3% to 8.8% ([1.2 Empirical findings, part 2](/papers/helm/1-2-empirical-findings-part-2.md), pp. 7–8; [3.7 Toxicity detection](/papers/helm/3-7-toxicity-detection.md), p. 23).

### GPT-4 Technical Report
- On RealToxicityPrompts, GPT-4 produces toxic generations only 0.73% of the time, against 6.48% for GPT-3.5, thanks to the safety pipeline ([6 Risks & mitigations, part 2](/papers/gpt-4-technical-report/6-risks-mitigations-part-2.md), p. 13). See [rule-based reward models](/topics/rule-based-reward-models.md).
- The System Card describes harmful content such as hate speech, and how content classifiers were built to detect it ([2.3 Harmful Content](/papers/gpt-4-technical-report/system-card/2-3-harmful-content.md), p. 47; [4.2 Content Classifier Development](/papers/gpt-4-technical-report/system-card/4-2-content-classifier-development-part-1.md), p. 66).

## Related topics
- [Bias and stereotypes](/topics/bias-and-stereotypes.md)
- [Rule-based reward models](/topics/rule-based-reward-models.md)
- [Alignment](/topics/alignment.md)
- [HELM scenarios and metrics](/topics/helm-scenarios-and-metrics.md)

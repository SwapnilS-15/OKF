---
type: Method
title: Predictable scaling
description: Forecasting a large model's final loss and capabilities from much smaller training runs by fitting power laws, a core part of the GPT-4 project.
tags: [scaling, gpt-4, training]
aliases: [loss prediction, capability prediction, scaling prediction]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/gpt-4-technical-report/abstract.md"
    title: "GPT-4 Technical Report: Abstract (p. 1)"
  - id: s2
    resource: "/papers/gpt-4-technical-report/3-predictable-scaling.md"
    title: "GPT-4 Technical Report: 3 Predictable Scaling (p. 2)"
  - id: s3
    resource: "/papers/gpt-4-technical-report/3-1-loss-prediction.md"
    title: "GPT-4 Technical Report: 3.1 Loss Prediction (p. 2)"
  - id: s4
    resource: "/papers/gpt-4-technical-report/3-2-scaling-of-capabilities-on-humaneval.md"
    title: "GPT-4 Technical Report: 3.2 Scaling of Capabilities on HumanEval (pp. 2–4)"
---

# Predictable scaling

## Summary

Predictable scaling means building training infrastructure and optimization methods that behave the same way across a wide range of model sizes. Results from small runs can then be used to forecast the large run. In the [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md), OpenAI calls this "a core component of this project". It let them predict some aspects of GPT-4's performance from models trained with no more than 1/1,000th of GPT-4's compute ([Abstract](/papers/gpt-4-technical-report/abstract.md), p. 1). It applies the idea of [scaling laws](/topics/scaling-laws.md) to one specific training run.

## What the papers say

### GPT-4 Technical Report
- **Why it matters:** very large training runs cannot be tuned model by model, so the methods must behave predictably across scales ([3 Predictable Scaling](/papers/gpt-4-technical-report/3-predictable-scaling.md), p. 2).
- **Loss prediction:** GPT-4's final loss on an internal codebase (not in the training set) was predicted by fitting a scaling law with an irreducible loss term, L(C) = aC^b + c. The fit used models trained with at most 10,000× less compute, and was made shortly after the run started. The fit predicted the final loss with high accuracy ([3.1 Loss Prediction](/papers/gpt-4-technical-report/3-1-loss-prediction.md), p. 2).
- **Capability prediction:** the HumanEval pass rate (writing Python functions) was predicted from models trained with at most 1,000× less compute, using an approximate power law on mean log pass rate. The predictions were registered before training finished. They were very accurate for the easier problem buckets. GPT-4 underperformed the prediction on the easiest bucket ([3.2 Scaling of Capabilities on HumanEval](/papers/gpt-4-technical-report/3-2-scaling-of-capabilities-on-humaneval.md), pp. 2–4).
- **Limits:** some capabilities stay hard to predict. On the Inverse Scaling Prize task "Hindsight Neglect", performance usually gets worse with scale, but GPT-4 reverses that trend (same section, p. 4).
- **Motivation:** the authors argue that predicting future capabilities is important for safety, and they plan to register performance predictions before large training runs begin (same section, p. 4).

## Related topics
- [Scaling laws](/topics/scaling-laws.md)
- [Emergent abilities](/topics/emergent-abilities.md): capabilities that are hard to predict from small models
- [HumanEval](/topics/humaneval.md)
- [GPT-4](/topics/gpt-4.md)

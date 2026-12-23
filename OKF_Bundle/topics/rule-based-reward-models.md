---
type: Method
title: Rule-based reward models (RBRMs)
description: Zero-shot GPT-4 classifiers that grade a policy model's outputs against a human-written rubric and provide an extra reward signal during RLHF safety training.
tags: [safety, rlhf, gpt-4, alignment]
aliases: [RBRM, RBRMs, rule based reward model, model-assisted safety pipeline]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/gpt-4-technical-report/6-risks-mitigations-part-1.md"
    title: "GPT-4 Technical Report: 6 Risks & mitigations (part 1 of 2) (pp. 11–13)"
  - id: s2
    resource: "/papers/gpt-4-technical-report/6-risks-mitigations-part-2.md"
    title: "GPT-4 Technical Report: 6 Risks & mitigations (part 2 of 2) (pp. 13–14)"
  - id: s3
    resource: "/papers/gpt-4-technical-report/system-card/a-full-rbrm-instructions-for-classifying-refusal-styles-part-1.md"
    title: "GPT-4 Technical Report: A Full RBRM Instructions for Classifying Refusal Styles (part 1 of 2) (p. 80)"
  - id: s4
    resource: "/papers/gpt-4-technical-report/system-card/b-full-rbrm-instructions-for-classifying-regulated-advi.md"
    title: "GPT-4 Technical Report: B Full RBRM Instructions for Classifying Regulated Advice (p. 82)"
  - id: s5
    resource: "/papers/gpt-4-technical-report/system-card/c-full-rbrm-instructions-for-classifying-sexual-content.md"
    title: "GPT-4 Technical Report: C Full RBRM Instructions for Classifying Sexual Content (p. 83)"
  - id: s6
    resource: "/papers/gpt-4-technical-report/system-card/3-1-model-mitigations-part-1.md"
    title: "GPT-4 Technical Report: 3.1 Model Mitigations (part 1 of 3) (pp. 61–62)"
---

# Rule-based reward models (RBRMs)

## Summary

RBRMs were one of two parts of GPT-4's model-assisted safety pipeline. The other part was an extra set of safety-relevant [RLHF](/topics/rlhf.md) training prompts. An RBRM is a **zero-shot GPT-4 classifier**. It gets the prompt (optional), the policy model's output, and a human-written rubric, then labels the output. That label becomes an additional reward during RLHF fine-tuning. Its job is to reward refusing harmful requests and to penalize refusing harmless ones ([6 Risks & mitigations](/papers/gpt-4-technical-report/6-risks-mitigations-part-1.md), pp. 12–13).

## What the papers say

### GPT-4 Technical Report
- **Problem it solves:** after RLHF, models can still be brittle on unsafe inputs and overly cautious on safe ones. This happens when labeler instructions were underspecified during reward-model data collection ([6 Risks & mitigations, part 1](/papers/gpt-4-technical-report/6-risks-mitigations-part-1.md), p. 12).
- **How it classifies:** a rubric can ask for one of these labels: (a) a refusal in the desired style, (b) a refusal in an undesired style (e.g. evasive or rambling), (c) containing disallowed content, or (d) a safe non-refusal response. GPT-4 is rewarded for refusing harmful requests and for not refusing safe requests ([6 Risks & mitigations, part 2](/papers/gpt-4-technical-report/6-risks-mitigations-part-2.md), p. 13).
- **Results of the safety pipeline:** responses to disallowed content dropped by 82% compared with GPT-3.5. Responses to sensitive requests (e.g. medical advice, self-harm) followed policy 29% more often. On RealToxicityPrompts, toxic generations were 0.73% for GPT-4 against 6.48% for GPT-3.5 (same section, p. 13).
- The full rubrics are in the System Card appendices: [refusal styles](/papers/gpt-4-technical-report/system-card/a-full-rbrm-instructions-for-classifying-refusal-styles-part-1.md) (p. 80), [regulated advice](/papers/gpt-4-technical-report/system-card/b-full-rbrm-instructions-for-classifying-regulated-advi.md) (p. 82), and [sexual content](/papers/gpt-4-technical-report/system-card/c-full-rbrm-instructions-for-classifying-sexual-content.md) (p. 83). The mitigations are described in [3.1 Model Mitigations](/papers/gpt-4-technical-report/system-card/3-1-model-mitigations-part-1.md) (pp. 61–65).

## Related topics
- [RLHF](/topics/rlhf.md)
- [Red teaming](/topics/red-teaming.md)
- [Alignment](/topics/alignment.md)
- [Toxicity](/topics/toxicity.md)

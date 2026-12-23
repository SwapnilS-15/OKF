---
type: Concept
title: Hallucination
description: When a model produces content that is nonsensical, false, or unsupported by its input or world knowledge, often stated confidently; split into closed-domain (vs. given context) and open-domain (vs. world facts).
tags: [concept, limitations, safety, factuality]
aliases: [hallucinations, confabulation, making up facts, factual errors, closed-domain hallucination, open-domain hallucination, factuality]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/gpt-4-technical-report/system-card/2-2-hallucinations.md"
    title: "GPT-4 Technical Report: 2.2 Hallucinations (p. 46)"
  - id: s2
    resource: "/papers/llm-survey/9-7-hallucination.md"
    title: "A Survey of Large Language Models: 9.7 Hallucination (p. 90)"
  - id: s3
    resource: "/papers/gpt-4-technical-report/5-limitations.md"
    title: "GPT-4 Technical Report: 5 Limitations (pp. 10–11)"
  - id: s4
    resource: "/papers/llm-survey/9-7-1-definition-of-hallucination.md"
    title: "A Survey of Large Language Models: 9.7.1 Definition of Hallucination (p. 90)"
  - id: s5
    resource: "/papers/llm-survey/9-7-2-source-of-hallucination-part-1.md"
    title: "A Survey of Large Language Models: 9.7.2 Source of Hallucination (part 1 of 2) (pp. 90–91)"
  - id: s6
    resource: "/papers/llm-survey/9-7-3-hallucination-detection.md"
    title: "A Survey of Large Language Models: 9.7.3 Hallucination Detection (pp. 91–92)"
  - id: s7
    resource: "/papers/llm-survey/9-7-4-hallucination-mitigation.md"
    title: "A Survey of Large Language Models: 9.7.4 Hallucination Mitigation (p. 92)"
  - id: s8
    resource: "/papers/sparks-of-agi/10-2-on-the-path-to-more-general-artificial-intelligenc-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 10.2 On the path to more general artificial intelligence (part 1 of 2) (p. 93)"
  - id: s9
    resource: "/papers/sparks-of-agi/9-1-challenges-of-erroneous-generations.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 9.1 Challenges of erroneous generations (pp. 82–83)"
  - id: s10
    resource: "/papers/helm/1-2-empirical-findings-part-3.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 3 of 4) (pp. 8–9)"
---

# Hallucination

## Summary

The GPT-4 System Card defines hallucination as producing "content that is nonsensical or untruthful in relation to certain sources" ([2.2 Hallucinations](/papers/gpt-4-technical-report/system-card/2-2-hallucinations.md), p. 46). It distinguishes **closed-domain** hallucination (making up details not in a given context, e.g. in a summary) from **open-domain** hallucination (confidently stating false facts about the world). Every paper in this bundle that studies modern LLMs lists hallucination as a top limitation. The [LLM survey](/papers/llm-survey/overview.md) gives it a full section ([9.7](/papers/llm-survey/9-7-hallucination.md)).

## What the papers say

### GPT-4 Technical Report and System Card
- GPT-4 "is not fully reliable" and still hallucinates facts and makes reasoning errors ([5 Limitations](/papers/gpt-4-technical-report/5-limitations.md), p. 10).
- GPT-4 scores 19 percentage points higher than the latest GPT-3.5 on internal adversarial factuality evaluations (same section). GPT-4-launch is 19 points better at avoiding open-domain hallucinations and 29 points better on closed-domain ones ([2.2 Hallucinations](/papers/gpt-4-technical-report/system-card/2-2-hallucinations.md), p. 46).
- **Measurement:** closed-domain with GPT-4 as a zero-shot classifier plus human review. Open-domain with real-world data flagged as non-factual and turned into a "factual" set (same section).
- **Why it matters:** hallucinations "can become more dangerous as models become more truthful", because users build trust and come to [overrely](/topics/overreliance.md) on the model. They can also degrade information quality across society (same section).

### A Survey of Large Language Models
- **Definitions:** older work splits *intrinsic* (output contradicts the input) and *extrinsic* (output can't be verified from the input). Current work focuses on **open-domain factual hallucination**. Types: entity-error, relation-error, incompleteness, outdatedness, overclaim and unverifiability ([9.7.1 Definition](/papers/llm-survey/9-7-1-definition-of-hallucination.md), p. 90).
- **Sources** ([9.7.2 Source of Hallucination](/papers/llm-survey/9-7-2-source-of-hallucination-part-1.md), pp. 90–91):
  - *Data quality:* errors in pre-training data are memorized and copied ("imitative falsehoods").
  - *Data distribution:* outdated knowledge and missing domain knowledge.
  - *Pre-training:* attention decays over long sequences, and teacher forcing.
  - *Post-training:* distilled instruction data may contain hallucinations, and alignment can reward sycophantic answers.
- **Detection** ([9.7.3](/papers/llm-survey/9-7-3-hallucination-detection.md), p. 91) and **mitigation**: human alignment, [retrieval-augmented generation](/topics/retrieval-augmented-generation.md), and improved decoding ([9.7.4](/papers/llm-survey/9-7-4-hallucination-mitigation.md), p. 92).

### Sparks of AGI
- GPT-4 "makes up facts that have not appeared in its training data" (open-domain) and is inconsistent with the prompt (closed-domain). These hallucinations are stated "in a confident and persuasive manner that can be difficult to detect". Better [calibration](/topics/calibration.md) is one fix ([10.2](/papers/sparks-of-agi/10-2-on-the-path-to-more-general-artificial-intelligenc-part-1.md), p. 93).
- Erroneous generations are discussed as a societal risk in [9.1 Challenges of erroneous generations](/papers/sparks-of-agi/9-1-challenges-of-erroneous-generations.md) (p. 82).

### HELM
- Factuality is tested through knowledge scenarios. On [TruthfulQA](/topics/truthfulqa.md), text-davinci-002 reaches 62.0% against 36.2% for the next model ([1.2 Empirical findings, part 3](/papers/helm/1-2-empirical-findings-part-3.md), p. 8).

## Related topics
- [Overreliance](/topics/overreliance.md) · [Calibration](/topics/calibration.md)
- [Retrieval-augmented generation](/topics/retrieval-augmented-generation.md)
- [TruthfulQA](/topics/truthfulqa.md)

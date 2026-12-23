---
type: Concept
title: Overreliance
description: Users trusting and depending on a model too much, so its mistakes go unnoticed; a risk that grows as models become more capable and convincing.
tags: [safety, risks, gpt-4, human-ai-interaction]
aliases: [over-reliance, automation bias, excessive trust]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/gpt-4-technical-report/system-card/2-13-overreliance.md"
    title: "GPT-4 Technical Report: 2.13 Overreliance (pp. 59–60)"
  - id: s2
    resource: "/papers/gpt-4-technical-report/system-card/2-2-hallucinations.md"
    title: "GPT-4 Technical Report: 2.2 Hallucinations (p. 46)"
  - id: s3
    resource: "/papers/llm-survey/10-conclusion-and-future-directions-part-3.md"
    title: "A Survey of Large Language Models: 10 CONCLUSION AND FUTURE DIRECTIONS (part 3 of 5) (pp. 97–98)"
---

# Overreliance

## Summary

The GPT-4 System Card says overreliance "occurs when users excessively trust and depend on the model, potentially leading to unnoticed mistakes and inadequate oversight" ([2.13 Overreliance](/papers/gpt-4-technical-report/system-card/2-13-overreliance.md), p. 59). It is closely tied to [hallucination](/topics/hallucination.md). GPT-4 still makes up facts, and it does so more convincingly than earlier models. The System Card expects overreliance to increase with model capability and reach.

## What the papers say

### GPT-4 System Card
- **Why GPT-4 makes it worse:** GPT-4 can make up facts, double down on incorrect information and do tasks wrongly. It often does this in a more convincing way, through an authoritative tone or by mixing errors into otherwise accurate detail ([2.13 Overreliance](/papers/gpt-4-technical-report/system-card/2-13-overreliance.md), p. 59).
- **How it happens:** users stop watching for errors, fail to provide oversight suited to the use case, or use the model in areas where they lack the expertise to spot mistakes. Dependency can also hold back new skills or lead to losing existing ones (pp. 59–60).
- **Hallucination link:** hallucinations can get *more* dangerous as models become more truthful, because users come to trust them ([2.2 Hallucinations](/papers/gpt-4-technical-report/system-card/2-2-hallucinations.md), p. 46).
- **Mitigations:** documentation and hedging language in the model. Developers are urged to document capabilities and limitations, avoid suggesting the model is human, and think about how changes to style or personality affect users ([2.13 Overreliance](/papers/gpt-4-technical-report/system-card/2-13-overreliance.md), p. 60).

### A Survey of Large Language Models
- Lists overreliance with privacy, disinformation and influence operations as LLM safety issues, and refers readers to the GPT-3/4 technical reports ([10 Conclusion and future directions](/papers/llm-survey/10-conclusion-and-future-directions-part-3.md), p. 97).

## Related topics
- [Hallucination](/topics/hallucination.md)
- [Calibration](/topics/calibration.md)
- [GPT-4](/topics/gpt-4.md)

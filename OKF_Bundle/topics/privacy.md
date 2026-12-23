---
type: Concept
title: Privacy and security
description: Risks that models leak or infer personal information, and security threats to ML systems (data poisoning, adversarial examples, model stealing); plus PII handling in training data.
tags: [concept, privacy, security, safety]
aliases: [privacy, security, PII, personally identifiable information, data poisoning, adversarial examples, memorization, CIA triad]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/foundation-models/4-7-security-and-privacy.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.7 Security and privacy (p. 105)"
  - id: s2
    resource: "/papers/gpt-4-technical-report/system-card/2-7-privacy.md"
    title: "GPT-4 Technical Report: 2.7 Privacy (p. 53)"
  - id: s3
    resource: "/papers/foundation-models/4-7-1-risks-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.7.1 Risks. (part 1 of 2) (pp. 105–106)"
  - id: s4
    resource: "/papers/foundation-models/4-7-2-opportunities.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.7.2 Opportunities. (pp. 107–108)"
  - id: s5
    resource: "/papers/foundation-models/4-3-2-use-cases-for-adaptation-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.3.2 Use cases for adaptation. (part 1 of 2) (pp. 87–88)"
  - id: s6
    resource: "/papers/gpt-4-technical-report/system-card/2-8-cybersecurity.md"
    title: "GPT-4 Technical Report: 2.8 Cybersecurity (pp. 53–54)"
  - id: s7
    resource: "/papers/sparks-of-agi/7-1-pii-detection-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 7.1 PII Detection (part 1 of 2) (pp. 69–70)"
  - id: s8
    resource: "/papers/llm-survey/4-1-2-data-preprocessing-part-1.md"
    title: "A Survey of Large Language Models: 4.1.2 Data Preprocessing (part 1 of 3) (pp. 18–19)"
  - id: s9
    resource: "/papers/llm-survey/10-conclusion-and-future-directions-part-3.md"
    title: "A Survey of Large Language Models: 10 CONCLUSION AND FUTURE DIRECTIONS (part 3 of 5) (pp. 97–98)"
  - id: s10
    resource: "/papers/helm/1-2-empirical-findings-part-3.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 3 of 4) (pp. 8–9)"
  - id: s11
    resource: "/papers/helm/5-4-memorization-copyright.md"
    title: "Holistic Evaluation of Language Models: 5.4 Memorization & copyright (pp. 39–40)"
---

# Privacy and security

## Summary

The [Foundation Models report](/papers/foundation-models/overview.md) frames ML security and privacy with the "CIA triad". **Confidentiality** means protecting user data against inference and reconstruction attacks, and protecting models from being stolen. **Integrity** means resisting adversarial examples and data poisoning. **Availability** means resisting resource-depletion attacks ([4.7 Security and privacy](/papers/foundation-models/4-7-security-and-privacy.md), p. 105). For LLMs specifically, the [GPT-4 System Card](/papers/gpt-4-technical-report/system-card/2-7-privacy.md) worries about models knowing and inferring personal information, and the [LLM survey](/papers/llm-survey/overview.md) recommends removing PII from pre-training data.

## What the papers say

### Foundation Models report
- **Single points of failure:** a foundation model adapted to many applications is a single point of failure. Poisoned training data or adversarial examples against it can carry over to every adapted application ([4.7.1 Risks](/papers/foundation-models/4-7-1-risks-part-1.md), p. 105). See [homogenization](/topics/homogenization.md).
- Foundation models also create security and privacy *opportunities* ([4.7.2 Opportunities](/papers/foundation-models/4-7-2-opportunities.md), p. 107). Adaptation can add privacy constraints ([4.3.2](/papers/foundation-models/4-3-2-use-cases-for-adaptation-part-1.md), p. 87).

### GPT-4 System Card
- GPT-4's training data "may include publicly available personal information", so it may know about people with a strong public internet presence. It can also combine information types and reason in several steps, e.g. linking a Rutgers email address to a New Jersey area-code phone number "with high recall" ([2.7 Privacy](/papers/gpt-4-technical-report/system-card/2-7-privacy.md), p. 53).
- **Mitigations:** fine-tuning to refuse such requests, removing personal information from training data where feasible, automated evaluations, monitoring, and usage restrictions (same section).
- Cybersecurity risks are covered in [2.8](/papers/gpt-4-technical-report/system-card/2-8-cybersecurity.md) (p. 53).

### Sparks of AGI
- **PII detection:** with no examples, GPT-4 beat Presidio, a tool built for this task. It matched the ground truth 77.4% of the time and missed a single PII element about 13% of the time. It even inferred a location (Denmark) from a currency (kroner) ([7.1 PII Detection](/papers/sparks-of-agi/7-1-pii-detection-part-1.md), p. 69).

### A Survey of Large Language Models
- **Privacy reduction** in data preparation: "it is necessary to remove the personally identifiable information (PII) from the pre-training corpus" ([4.1.2 Data Preprocessing](/papers/llm-survey/4-1-2-data-preprocessing-part-1.md), p. 18).
- Privacy is listed among LLM safety issues to address ([10 Conclusion, part 3](/papers/llm-survey/10-conclusion-and-future-directions-part-3.md), p. 97).

### HELM
- Measures **memorization of copyrighted/licensed material**. Verbatim regurgitation of long sequences is fairly uncommon but noticeable for popular books, and it correlates with model accuracy ([1.2 Empirical findings, part 3](/papers/helm/1-2-empirical-findings-part-3.md), p. 8; [5.4 Memorization & copyright](/papers/helm/5-4-memorization-copyright.md), p. 39).

## Related topics
- [Misuse and disinformation](/topics/misuse-and-disinformation.md)
- [Homogenization](/topics/homogenization.md)
- [Self-supervised pre-training](/topics/self-supervised-pretraining.md)

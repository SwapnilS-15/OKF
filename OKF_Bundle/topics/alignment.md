---
type: Concept
title: Alignment
description: Making models behave in line with human values and intentions (helpful, honest, harmless), via methods like RLHF, red teaming and safety reward models; also the wider field of AI safety.
tags: [concept, alignment, safety, post-training]
aliases: [human alignment, AI alignment, AI safety, HHH, helpful honest harmless, alignment tuning, alignment tax]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/llm-survey/5-2-1-background-and-criteria-for-alignment.md"
    title: "A Survey of Large Language Models: 5.2.1 Background and Criteria for Alignment (pp. 36–37)"
  - id: s2
    resource: "/papers/llm-survey/5-2-3-reinforcement-learning-from-human-feedback-part-1.md"
    title: "A Survey of Large Language Models: 5.2.3 Reinforcement Learning from Human Feedback (part 1 of 3) (p. 38)"
  - id: s3
    resource: "/papers/llm-survey/5-2-4-alignment-without-rlhf-part-1.md"
    title: "A Survey of Large Language Models: 5.2.4 Alignment without RLHF (part 1 of 3) (p. 40)"
  - id: s4
    resource: "/papers/llm-survey/7-2-1-human-alignment.md"
    title: "A Survey of Large Language Models: 7.2.1 Human Alignment (p. 62)"
  - id: s5
    resource: "/papers/llm-survey/10-conclusion-and-future-directions-part-3.md"
    title: "A Survey of Large Language Models: 10 CONCLUSION AND FUTURE DIRECTIONS (part 3 of 5) (pp. 97–98)"
  - id: s6
    resource: "/papers/gpt-4-technical-report/6-risks-mitigations-part-1.md"
    title: "GPT-4 Technical Report: 6 Risks & mitigations (part 1 of 2) (pp. 11–13)"
  - id: s7
    resource: "/papers/gpt-4-technical-report/system-card/3-1-model-mitigations-part-1.md"
    title: "GPT-4 Technical Report: 3.1 Model Mitigations (part 1 of 3) (pp. 61–62)"
  - id: s8
    resource: "/papers/gpt-4-technical-report/system-card/4-1-usage-policies-and-monitoring.md"
    title: "GPT-4 Technical Report: 4.1 Usage Policies and Monitoring (p. 66)"
  - id: s9
    resource: "/papers/gpt-4-technical-report/system-card/2-9-potential-for-risky-emergent-behaviors.md"
    title: "GPT-4 Technical Report: 2.9 Potential for Risky Emergent Behaviors (pp. 54–56)"
  - id: s10
    resource: "/papers/foundation-models/4-9-ai-safety-and-alignment.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.9 AI safety and alignment (p. 114)"
  - id: s11
    resource: "/papers/foundation-models/4-9-1-traditional-problems-in-ai-safety.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.9.1 Traditional problems in AI safety. (pp. 114–115)"
  - id: s12
    resource: "/papers/foundation-models/4-9-2-current-foundation-models-and-ai-safety-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.9.2 Current foundation models and AI safety. (part 1 of 2) (pp. 115–116)"
  - id: s13
    resource: "/papers/foundation-models/4-9-3-potential-catastrophic-risks-from-future-foundati.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.9.3 Potential catastrophic risks from future foundation models. (pp. 116–117)"
  - id: s14
    resource: "/papers/sparks-of-agi/10-1-definitions-of-intelligence-ai-and-agi.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 10.1 Definitions of intelligence, AI, and AGI (pp. 92–93)"
---

# Alignment

## Summary

Pre-training optimizes word prediction and "lack[s] the consideration of human values or preferences". So LLMs may fabricate information, pursue wrong objectives, or produce harmful, misleading and biased output. **Human alignment** aims to make them act in line with human expectations ([5.2.1 Background and Criteria for Alignment](/papers/llm-survey/5-2-1-background-and-criteria-for-alignment.md), p. 36). The usual criteria are **helpful, honest and harmless**. The main technique is [RLHF](/topics/rlhf.md), supported by [red teaming](/topics/red-teaming.md) and non-RL methods.

## What the papers say

### A Survey of Large Language Models
- **Criteria** ([5.2.1](/papers/llm-survey/5-2-1-background-and-criteria-for-alignment.md), pp. 36–37):
  - *Helpfulness:* assist users concisely and efficiently, and ask for clarification when needed. It is hard because user intent is hard to define.
  - *Honesty:* give accurate information and convey uncertainty.
  - *Harmlessness:* avoid offensive or discriminatory output and refuse malicious requests.
- **Alignment tax:** alignment may somewhat reduce general abilities (p. 36).
- **Methods:** [RLHF](/topics/rlhf.md) ([5.2.3](/papers/llm-survey/5-2-3-reinforcement-learning-from-human-feedback-part-1.md)), alignment without RLHF, e.g. DPO ([5.2.4](/papers/llm-survey/5-2-4-alignment-without-rlhf-part-1.md)), and [red teaming](/topics/red-teaming.md). Human alignment is also evaluated as an advanced ability in [7.2.1 Human Alignment](/papers/llm-survey/7-2-1-human-alignment.md) (p. 62).
- **Future directions:** safety and alignment stay central challenges. Hallucinations and elicited harmful content remain, and RLHF depends heavily on high-quality human feedback ([10 Conclusion, part 3](/papers/llm-survey/10-conclusion-and-future-directions-part-3.md), p. 97).

### GPT-4 Technical Report and System Card
- OpenAI "invested significant effort towards improving the safety and alignment of GPT-4" through expert [red teaming](/topics/red-teaming.md) and a model-assisted safety pipeline (RLHF plus [rule-based reward models](/topics/rule-based-reward-models.md)) ([6 Risks & mitigations](/papers/gpt-4-technical-report/6-risks-mitigations-part-1.md), p. 11).
- The System Card describes mitigations across the whole deployment process ([3.1 Model Mitigations](/papers/gpt-4-technical-report/system-card/3-1-model-mitigations-part-1.md), p. 61) and system-level measures such as usage policies and monitoring ([4.1](/papers/gpt-4-technical-report/system-card/4-1-usage-policies-and-monitoring.md), p. 66).
- Risks for very advanced AI, such as power seeking, were tested by ARC ([2.9](/papers/gpt-4-technical-report/system-card/2-9-potential-for-risky-emergent-behaviors.md), p. 54).

### Foundation Models report
- **AI safety** "concerns itself with potential accidents, hazards, and risks of advanced AI models, especially larger-scale risks to communities or societies". The generality of foundation models lets safety researchers revisit core questions ([4.9 AI safety and alignment](/papers/foundation-models/4-9-ai-safety-and-alignment.md), p. 114). It covers traditional problems ([4.9.1](/papers/foundation-models/4-9-1-traditional-problems-in-ai-safety.md)), current foundation models ([4.9.2](/papers/foundation-models/4-9-2-current-foundation-models-and-ai-safety-part-1.md)) and potential catastrophic risks from future models ([4.9.3](/papers/foundation-models/4-9-3-potential-catastrophic-risks-from-future-foundati.md), p. 116).

### Sparks of AGI
- If LLMs are given agency and intrinsic motivation, "great care would have to be taken on alignment" ([10.1](/papers/sparks-of-agi/10-1-definitions-of-intelligence-ai-and-agi.md), p. 92).

## Related topics
- [RLHF](/topics/rlhf.md) · [Instruction tuning](/topics/instruction-tuning.md)
- [Red teaming](/topics/red-teaming.md) · [Rule-based reward models](/topics/rule-based-reward-models.md)
- [Hallucination](/topics/hallucination.md) · [Toxicity](/topics/toxicity.md)

---
type: Method
title: Red teaming
description: Adversarial testing of a model, by experts or automated means, to find harmful behaviours and vulnerabilities so they can be mitigated before deployment.
tags: [safety, alignment, evaluation, gpt-4]
aliases: [red team, red-teaming, adversarial testing, expert red teaming]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/gpt-4-technical-report/system-card/2-1-1-qualitative-evaluations-part-1.md"
    title: "GPT-4 Technical Report: 2.1.1 Qualitative Evaluations (part 1 of 2) (pp. 44–45)"
  - id: s2
    resource: "/papers/gpt-4-technical-report/6-risks-mitigations-part-1.md"
    title: "GPT-4 Technical Report: 6 Risks & mitigations (part 1 of 2) (pp. 11–13)"
  - id: s3
    resource: "/papers/gpt-4-technical-report/system-card/1-1-overview-of-findings-and-mitigations-part-1.md"
    title: "GPT-4 Technical Report: 1.1 Overview of findings and mitigations (part 1 of 2) (pp. 42–43)"
  - id: s4
    resource: "/papers/gpt-4-technical-report/system-card/2-10-interactions-with-other-systems-part-1.md"
    title: "GPT-4 Technical Report: 2.10 Interactions with other systems (part 1 of 2) (p. 56)"
  - id: s5
    resource: "/papers/gpt-4-technical-report/system-card/2-9-potential-for-risky-emergent-behaviors.md"
    title: "GPT-4 Technical Report: 2.9 Potential for Risky Emergent Behaviors (pp. 54–56)"
  - id: s6
    resource: "/papers/llm-survey/5-2-1-background-and-criteria-for-alignment.md"
    title: "A Survey of Large Language Models: 5.2.1 Background and Criteria for Alignment (pp. 36–37)"
---

# Red teaming

## Summary

Red teaming is "a structured effort to find flaws and vulnerabilities in a plan, organization, or technical system, often performed by dedicated 'red teams' that seek to adopt an attacker's mindset and methods". The [GPT-4 System Card](/papers/gpt-4-technical-report/system-card/2-1-1-qualitative-evaluations-part-1.md) uses that definition (p. 45). For GPT-4, more than 50 experts adversarially tested early model versions. Their findings fed directly into training data and mitigations. The [LLM survey](/papers/llm-survey/overview.md) treats red teaming as one way to meet [alignment](/topics/alignment.md) criteria.

## What the papers say

### GPT-4 Technical Report and System Card
- **Who:** more than 50 experts in fields including long-term AI alignment risks, cybersecurity, biorisk and international security ([6 Risks & mitigations](/papers/gpt-4-technical-report/6-risks-mitigations-part-1.md), pp. 11–12). The System Card adds fairness, dis/misinformation, chemistry, nuclear risks, economics, HCI, law, education and healthcare ([2.1.1 Qualitative Evaluations](/papers/gpt-4-technical-report/system-card/2-1-1-qualitative-evaluations-part-1.md), p. 45).
- **What they tested:** early versions (GPT-4-early) and models with mitigations still in development. The base model was hard for red teamers to use, so the System Card compares GPT-4-early with GPT-4-launch ([1.1 Overview of findings](/papers/gpt-4-technical-report/system-card/1-1-overview-of-findings-and-mitigations-part-1.md), p. 42).
- **Iterative process:** start from hypotheses about the highest-risk areas, test them, add mitigations, then test again ([2.1.1 Qualitative Evaluations](/papers/gpt-4-technical-report/system-card/2-1-1-qualitative-evaluations-part-1.md), p. 45).
- **Effect:** expert data was used, for example, to improve refusals on how to synthesize dangerous chemicals (Table 5, [6 Risks & mitigations](/papers/gpt-4-technical-report/6-risks-mitigations-part-1.md), p. 12).
- **Tool-augmented and agentic tests:** red teamers tested GPT-4 combined with other tools, e.g. a chemistry task to find and purchase similar compounds ([2.10 Interactions with other systems](/papers/gpt-4-technical-report/system-card/2-10-interactions-with-other-systems-part-1.md), p. 56). The Alignment Research Center (ARC) tested power-seeking and autonomous replication; see [risky emergent behaviours](/topics/emergent-abilities.md) and [2.9](/papers/gpt-4-technical-report/system-card/2-9-potential-for-risky-emergent-behaviors.md) (pp. 54–56).

### A Survey of Large Language Models
- Red teaming uses "manual or automated means to probe LLMs in an adversarial way to generate harmful outputs and then updates LLMs to prevent such outputs" ([5.2.1 Background and Criteria for Alignment](/papers/llm-survey/5-2-1-background-and-criteria-for-alignment.md), p. 37).

## Related topics
- [Rule-based reward models](/topics/rule-based-reward-models.md)
- [Alignment](/topics/alignment.md)
- [Misuse and disinformation](/topics/misuse-and-disinformation.md)

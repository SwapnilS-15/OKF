---
type: Concept
title: Emergent abilities
description: Abilities that are absent in small models but appear, often suddenly, in large ones (e.g. in-context learning, instruction following, step-by-step reasoning); also the source of unpredictable risks.
tags: [concept, scaling, llm, emergence, safety]
aliases: [emergence, emergent ability, emergent behavior, phase transition, risky emergent behaviors]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/llm-survey/2-1-background-for-llms-part-2.md"
    title: "A Survey of Large Language Models: 2.1 Background for LLMs (part 2 of 5) (p. 5)"
  - id: s2
    resource: "/papers/foundation-models/1-1-emergence-and-homogenization-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 1.1 Emergence and homogenization (part 1 of 3) (pp. 3–4)"
  - id: s3
    resource: "/papers/llm-survey/2-1-background-for-llms-part-3.md"
    title: "A Survey of Large Language Models: 2.1 Background for LLMs (part 3 of 5) (pp. 5–6)"
  - id: s4
    resource: "/papers/foundation-models/1-1-emergence-and-homogenization-part-3.md"
    title: "On the Opportunities and Risks of Foundation Models: 1.1 Emergence and homogenization (part 3 of 3) (pp. 5–6)"
  - id: s5
    resource: "/papers/gpt-4-technical-report/system-card/2-9-potential-for-risky-emergent-behaviors.md"
    title: "GPT-4 Technical Report: 2.9 Potential for Risky Emergent Behaviors (pp. 54–56)"
  - id: s6
    resource: "/papers/gpt-4-technical-report/3-2-scaling-of-capabilities-on-humaneval.md"
    title: "GPT-4 Technical Report: 3.2 Scaling of Capabilities on HumanEval (pp. 2–4)"
  - id: s7
    resource: "/papers/sparks-of-agi/9-3-bias-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 9.3 Bias (part 1 of 4) (pp. 86–87)"
  - id: s8
    resource: "/papers/sparks-of-agi/10-3-what-is-actually-happening.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 10.3 What is actually happening? (pp. 94–95)"
  - id: s9
    resource: "/papers/helm/1-2-empirical-findings-part-4.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 4 of 4) (pp. 9–10)"
---

# Emergent abilities

## Summary

The [LLM survey](/papers/llm-survey/overview.md) gives the standard definition: "the abilities that are not present in small models but arise in large models". Performance jumps well above random once scale passes some threshold, like a phase transition in physics ([2.1 Background for LLMs, part 2](/papers/llm-survey/2-1-background-for-llms-part-2.md), p. 5). The [Foundation Models report](/papers/foundation-models/overview.md) uses *emergence* more broadly: behaviour that is "implicitly induced rather than explicitly constructed". It is "both the source of scientific excitement and anxiety about unanticipated consequences" ([1.1](/papers/foundation-models/1-1-emergence-and-homogenization-part-1.md), p. 3).

## What the papers say

### A Survey of Large Language Models
Three typical emergent abilities ([2.1, parts 2–3](/papers/llm-survey/2-1-background-for-llms-part-2.md), pp. 5–6):
- **[In-context learning](/topics/in-context-learning.md):** strong in 175B GPT-3 but not in GPT-1/GPT-2. It depends on the task: 3-digit arithmetic emerges at 13B, but even 175B GPT-3 does poorly on Persian QA.
- **Instruction following** (via [instruction tuning](/topics/instruction-tuning.md)): instruction-tuned LaMDA-PT beat the untuned model on unseen tasks only at 68B, not at 8B or below. PaLM needs at least 62B for broad benchmark performance.
- **Step-by-step reasoning** (via [chain-of-thought prompting](/topics/chain-of-thought-prompting.md)): helps PaLM and LaMDA above 60B, and the gain is clearer above 100B.
- **Debate:** emergence may partly come from discontinuous evaluation metrics; with different metrics the sharp curves can disappear. Users still experience performance in a discontinuous way ([2.1, part 3](/papers/llm-survey/2-1-background-for-llms-part-3.md), p. 6). Compare [scaling laws](/topics/scaling-laws.md), which describe smooth improvement.

### Foundation Models report
- GPT-3 (175B vs GPT-2's 1.5B) allows in-context learning, "an emergent property that was neither specifically trained for nor anticipated to arise" ([1.1, part 3](/papers/foundation-models/1-1-emergence-and-homogenization-part-3.md), p. 5).
- Because power comes from emergent qualities, existing foundation models are hard to understand and have unexpected failure modes. Combined with [homogenization](/topics/homogenization.md) this is "risky business" (p. 6).

### GPT-4 System Card
- **Risky emergent behaviours:** "Novel capabilities often emerge in more powerful models". Of particular concern are long-term planning, power-seeking and "agentic" behaviour. The Alignment Research Center (ARC) tested whether early GPT-4 versions could autonomously replicate and acquire resources. It found GPT-4 "ineffective at autonomously replicating, acquiring resources, and avoiding being shut down 'in the wild'" ([2.9 Potential for Risky Emergent Behaviors](/papers/gpt-4-technical-report/system-card/2-9-potential-for-risky-emergent-behaviors.md), pp. 54–55).
- The main report notes some capabilities "remain hard to predict" from small models ([3.2](/papers/gpt-4-technical-report/3-2-scaling-of-capabilities-on-humaneval.md), p. 4).

### Sparks of AGI
- Calls GPT-4's abilities a "phase transition" compared with earlier models ([9.3 Bias](/papers/sparks-of-agi/9-3-bias-part-1.md), p. 86). Explaining emergence is a key open question; it has been proved only in toy models ([10.3 What is actually happening?](/papers/sparks-of-agi/10-3-what-is-actually-happening.md), p. 94).

### HELM
- Sees a clear threshold effect: models that win accuracy comparisons well above chance all have at least 50B parameters ([1.2, part 4](/papers/helm/1-2-empirical-findings-part-4.md), p. 10).

## Related topics
- [Scaling laws](/topics/scaling-laws.md) · [Predictable scaling](/topics/predictable-scaling.md)
- [In-context learning](/topics/in-context-learning.md) · [Chain-of-thought prompting](/topics/chain-of-thought-prompting.md)
- [Homogenization](/topics/homogenization.md)

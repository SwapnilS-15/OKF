---
type: Concept
title: Explainability and interpretability
description: Understanding why a model behaves as it does, through its own explanations (output- vs process-consistency in GPT-4) or by analysing its behaviour and internal mechanisms.
tags: [concept, interpretability, explainability, transparency]
aliases: [interpretability, explainability, explanations, self-explanation, post-hoc explanation, transparency, mechanistic interpretability]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/foundation-models/4-11-interpretability.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.11 Interpretability (pp. 123–124)"
  - id: s2
    resource: "/papers/foundation-models/4-11-1-characterizing-behavior-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.11.1 Characterizing behavior. (part 1 of 2) (pp. 124–125)"
  - id: s3
    resource: "/papers/foundation-models/4-11-2-explaining-behavior.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.11.2 Explaining behavior. (pp. 125–126)"
  - id: s4
    resource: "/papers/foundation-models/4-11-3-characterizing-model-mechanisms-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.11.3 Characterizing model mechanisms. (part 1 of 2) (pp. 126–127)"
  - id: s5
    resource: "/papers/foundation-models/4-11-4-impacts-of-non-interpretability-and-interpretabi.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.11.4 Impacts of non-interpretability and interpretability. (p. 128)"
  - id: s6
    resource: "/papers/foundation-models/5-6-1-homogenization-and-scale-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 5.6.1 Homogenization and scale. (part 1 of 2) (pp. 152–153)"
  - id: s7
    resource: "/papers/sparks-of-agi/6-2-talking-to-humans-explainability-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 6.2 Talking to Humans: Explainability (part 1 of 5) (pp. 60–61)"
  - id: s8
    resource: "/papers/sparks-of-agi/6-2-talking-to-humans-explainability-part-2.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 6.2 Talking to Humans: Explainability (part 2 of 5) (pp. 61–64)"
  - id: s9
    resource: "/papers/sparks-of-agi/10-2-on-the-path-to-more-general-artificial-intelligenc-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 10.2 On the path to more general artificial intelligence (part 1 of 2) (p. 93)"
  - id: s10
    resource: "/papers/sparks-of-agi/e-1-explanation-agent-mismatches-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: E.1 Explanation Agent Mismatches (part 1 of 2) (p. 142)"
  - id: s11
    resource: "/papers/sparks-of-agi/10-3-what-is-actually-happening.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 10.3 What is actually happening? (pp. 94–95)"
  - id: s12
    resource: "/papers/helm/abstract.md"
    title: "Holistic Evaluation of Language Models: Abstract (pp. 1–2)"
---

# Explainability and interpretability

## Summary

Foundation models learn many behaviours from huge, varied data and "are able to do unforeseen tasks and do these tasks in unforeseen ways". This creates "unprecedented challenges for understanding their behavior" ([Foundation Models report 4.11 Interpretability](/papers/foundation-models/4-11-interpretability.md), p. 123). [Sparks of AGI](/papers/sparks-of-agi/overview.md) looks at the other side: can GPT-4 **explain itself**? It finds the explanations fluent and output-consistent, but not always faithful to what the model actually does.

## What the papers say

### Foundation Models report
- GPT-3 was trained "simply to predict the next word", yet gained abilities "that far exceed those that one would associate with next word prediction". That gap is why interpretability matters ([4.11](/papers/foundation-models/4-11-interpretability.md), p. 123).
- Three levels: [characterizing behaviour](/papers/foundation-models/4-11-1-characterizing-behavior-part-1.md), [explaining behaviour](/papers/foundation-models/4-11-2-explaining-behavior.md), and [characterizing model mechanisms](/papers/foundation-models/4-11-3-characterizing-model-mechanisms-part-1.md). Societal impacts are in [4.11.4](/papers/foundation-models/4-11-4-impacts-of-non-interpretability-and-interpretabi.md) (pp. 124–128).
- Non-interpretability makes [homogenization](/topics/homogenization.md) riskier, because flaws are hard to predict and fix ([5.6.1](/papers/foundation-models/5-6-1-homogenization-and-scale-part-1.md), p. 152).

### Sparks of AGI
- **Self-explanation is hard for an LLM:** GPT-4 has no single, fixed "self". It simulates a process given its input, so its explanations depend heavily on context and formatting ([6.2 Talking to Humans: Explainability](/papers/sparks-of-agi/6-2-talking-to-humans-explainability-part-1.md), p. 60).
- **Two quality criteria:** *output consistency* (the explanation plausibly accounts for the output) and *process consistency* (it predicts how the model behaves on other inputs). GPT-4 is "remarkably good" at output-consistent explanations, "even when the output is nonsensical or wrong". For example, it confidently justified a made-up airport detail ([6.2, part 2](/papers/sparks-of-agi/6-2-talking-to-humans-explainability-part-2.md), p. 62).
- Using explanations to verify decisions only works if both the task process and the explanation process are modelled accurately ([10.2](/papers/sparks-of-agi/10-2-on-the-path-to-more-general-artificial-intelligenc-part-1.md), p. 93). More examples are in [E.1 Explanation Agent Mismatches](/papers/sparks-of-agi/e-1-explanation-agent-mismatches-part-1.md) (p. 142).
- The study is "entirely phenomenological": it doesn't explain *how* GPT-4 reasons ([10.3](/papers/sparks-of-agi/10-3-what-is-actually-happening.md), p. 94).

### HELM
- HELM's stated aim is to "improve the transparency of language models" by releasing all prompts and completions ([Abstract](/papers/helm/abstract.md), p. 1).

## Related topics
- [Theory of mind](/topics/theory-of-mind.md)
- [Hallucination](/topics/hallucination.md)
- [Emergent abilities](/topics/emergent-abilities.md)

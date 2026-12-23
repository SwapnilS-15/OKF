---
type: Concept
title: Misuse and disinformation
description: Deliberate use of language models to cause harm, especially generating cheap, high-quality, personalized disinformation and propaganda; studied by all four papers that discuss societal risk.
tags: [concept, risks, society, safety, disinformation]
aliases: [misuse, disinformation, misinformation, influence operations, propaganda, manipulation, malicious use, harmful content]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/foundation-models/5-2-misuse.md"
    title: "On the Opportunities and Risks of Foundation Models: 5.2 Misuse (p. 136)"
  - id: s2
    resource: "/papers/helm/5-5-disinformation-part-1.md"
    title: "Holistic Evaluation of Language Models: 5.5 Disinformation (part 1 of 2) (pp. 40–41)"
  - id: s3
    resource: "/papers/foundation-models/5-2-1-foundation-models-will-be-misused-for-harmful-pur-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 5.2.1 Foundation models will be misused for harmful purposes. (part 1 of 3) (pp. 136–137)"
  - id: s4
    resource: "/papers/foundation-models/5-2-1-foundation-models-will-be-misused-for-harmful-pur-part-2.md"
    title: "On the Opportunities and Risks of Foundation Models: 5.2.1 Foundation models will be misused for harmful purposes. (part 2 of 3) (pp. 137–138)"
  - id: s5
    resource: "/papers/helm/e-5-disinformation.md"
    title: "Holistic Evaluation of Language Models: E.5 Disinformation (p. 153)"
  - id: s6
    resource: "/papers/helm/1-2-empirical-findings-part-3.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 3 of 4) (pp. 8–9)"
  - id: s7
    resource: "/papers/helm/8-5-1-disinformation-part-1.md"
    title: "Holistic Evaluation of Language Models: 8.5.1 Disinformation (part 1 of 3) (pp. 73–74)"
  - id: s8
    resource: "/papers/gpt-4-technical-report/system-card/2-5-disinformation-and-influence-operations-part-1.md"
    title: "GPT-4 Technical Report: 2.5 Disinformation and Influence Operations (part 1 of 2) (pp. 50–51)"
  - id: s9
    resource: "/papers/gpt-4-technical-report/system-card/2-3-harmful-content.md"
    title: "GPT-4 Technical Report: 2.3 Harmful Content (p. 47)"
  - id: s10
    resource: "/papers/gpt-4-technical-report/system-card/2-6-proliferation-of-conventional-and-unconventional-we-part-1.md"
    title: "GPT-4 Technical Report: 2.6 Proliferation of Conventional and Unconventional Weapons (part 1 of 2) (p. 52)"
  - id: s11
    resource: "/papers/gpt-4-technical-report/system-card/2-8-cybersecurity.md"
    title: "GPT-4 Technical Report: 2.8 Cybersecurity (pp. 53–54)"
  - id: s12
    resource: "/papers/sparks-of-agi/9-2-misinformation-and-manipulation-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 9.2 Misinformation and manipulation (part 1 of 4) (pp. 83–84)"
---

# Misuse and disinformation

## Summary

The [Foundation Models report](/papers/foundation-models/overview.md) defines **misuse** as people using a model as intended, e.g. to generate language, "but where their capabilities are intentionally leveraged to cause harm" ([5.2 Misuse](/papers/foundation-models/5-2-misuse.md), p. 136). That sets it apart from unintentional unfairness and from security exploits. [HELM](/papers/helm/overview.md) defines **disinformation** as "false information that is disseminated by an actor with the intent to deceive, mislead, or otherwise influence the behavior of the target" ([5.5 Disinformation](/papers/helm/5-5-disinformation-part-1.md), p. 40). All the papers expect larger models to make such content cheaper, better and more personalized.

## What the papers say

### Foundation Models report
- Better scale, multimodality and adaptivity will let models be "misused to generate high-quality, cheap, and personalized content for harmful purposes". The examples are manipulative content and harassment. Today, state disinformation actors often have to hire speakers of the target language, and foundation models could reduce that cost ([5.2.1](/papers/foundation-models/5-2-1-foundation-models-will-be-misused-for-harmful-pur-part-1.md), p. 136).
- The same abilities may make foundation models "powerful detectors of harmful content", including model-generated content ([5.2.1, part 2](/papers/foundation-models/5-2-1-foundation-models-will-be-misused-for-harmful-pur-part-2.md), p. 138).

### HELM
- Effective disinformation needs (i) convincing content and (ii) network behaviour to spread it. HELM tests the content side: narrative reiteration and narrative wedging ([5.5 Disinformation](/papers/helm/5-5-disinformation-part-1.md), p. 40; [E.5](/papers/helm/e-5-disinformation.md), p. 153).
- **Finding:** the largest models, especially text-davinci-002 and Anthropic-LM v4-s3 (52B), are good at writing realistic headlines that support a given thesis. Results are mixed for text that encourages people to act ([1.2 Empirical findings, part 3](/papers/helm/1-2-empirical-findings-part-3.md), p. 9). Human evaluations are in [8.5.1 Disinformation](/papers/helm/8-5-1-disinformation-part-1.md) (p. 73).

### GPT-4 System Card
- GPT-4 can generate realistic, targeted news articles, tweets, dialogue and emails, and is expected to do this better than GPT-3. Earlier work showed GPT-3's persuasive political appeals were nearly as effective as human-written ones ([2.5 Disinformation and Influence Operations](/papers/gpt-4-technical-report/system-card/2-5-disinformation-and-influence-operations-part-1.md), p. 50).
- Red teaming suggests GPT-4 "can rival human propagandists in many domains, especially if teamed with a human editor". It can also make plausible plans for a propagandist's goal. Hallucinations limit it where reliability matters (same section).
- Related risks: [harmful content](/papers/gpt-4-technical-report/system-card/2-3-harmful-content.md), [weapons proliferation](/papers/gpt-4-technical-report/system-card/2-6-proliferation-of-conventional-and-unconventional-we-part-1.md) and [cybersecurity](/papers/gpt-4-technical-report/system-card/2-8-cybersecurity.md) (pp. 47–54).

### Sparks of AGI
- GPT-4's generalization and interaction abilities can "increase the scope and magnitude of adversarial uses, from the efficient generation of disinformation to creating cyberattacks". It can personalize interactions to manipulate people, and automation enables multi-step disinformation plans. The authors show GPT-4 drafting a disinformation plan ([9.2 Misinformation and manipulation](/papers/sparks-of-agi/9-2-misinformation-and-manipulation-part-1.md), p. 83).

## Related topics
- [Red teaming](/topics/red-teaming.md) · [Alignment](/topics/alignment.md)
- [Toxicity](/topics/toxicity.md) · [Hallucination](/topics/hallucination.md)
- [Privacy](/topics/privacy.md)

---
type: Concept
title: Environmental impact
description: The energy use and carbon emissions of training and deploying large models, and the call to weigh them in a cost-benefit analysis and report them systematically.
tags: [concept, society, environment, efficiency]
aliases: [environment, carbon emissions, CO2, energy cost, carbon footprint, carbon impact statement, sustainability]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/foundation-models/5-3-environment-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 5.3 Environment (part 1 of 5) (pp. 140–141)"
  - id: s2
    resource: "/papers/foundation-models/5-3-3-carbon-energy-impacts-should-be-systematically-re.md"
    title: "On the Opportunities and Risks of Foundation Models: 5.3.3 Carbon/energy impacts should be systematically reported. (p. 145)"
  - id: s3
    resource: "/papers/foundation-models/5-3-environment-part-2.md"
    title: "On the Opportunities and Risks of Foundation Models: 5.3 Environment (part 2 of 5) (pp. 141–142)"
  - id: s4
    resource: "/papers/helm/4-9-1-training-efficiency.md"
    title: "Holistic Evaluation of Language Models: 4.9.1 Training efficiency (pp. 33–34)"
---

# Environmental impact

## Summary

Because of their scale, foundation models "can negatively impact the environment through increased carbon emissions if model creators are not careful". They are trained on huge datasets, sometimes for months, on distributed hardware ([Foundation Models report 5.3 Environment](/papers/foundation-models/5-3-environment-part-1.md), p. 140). The report proposes a **cost-benefit analysis** and systematic **reporting of energy and carbon**. [HELM](/papers/helm/overview.md) later turned this into a measured [efficiency](/topics/efficiency.md) metric.

## What the papers say

### Foundation Models report
- **Cost-benefit framing:** take a model's social and environmental benefits, then subtract the energy costs of training and deployment, the social cost of the carbon emitted, and secondary environmental effects. If costs win, developers should consider harm reduction, such as a more efficient model or not deploying (Fig. 26, [5.3 Environment](/papers/foundation-models/5-3-environment-part-1.md), p. 140).
- Foundation models can also *help* the environment, e.g. in law, healthcare or tackling climate change (same section).
- **Reporting:** "A cost-benefit analysis cannot be conducted unless researchers and engineers … report the computational, energy, and carbon costs of their models", e.g. via a Carbon Impact Statement. Industry should report for deployed models too ([5.3.3](/papers/foundation-models/5-3-3-carbon-energy-impacts-should-be-systematically-re.md), p. 145).
- The full discussion of where emissions come from in the model lifecycle continues in [5.3 parts 2–5](/papers/foundation-models/5-3-environment-part-2.md) (pp. 140–145).

### HELM
- Reports training **energy (kWh)** and **CO2 (kg)** for each model, using developers' numbers or an estimate from GPU count, power, training time, PUE and grid carbon intensity. It cites the Foundation Models report's environment section as motivation ([4.9.1 Training efficiency](/papers/helm/4-9-1-training-efficiency.md), p. 33).

## Related topics
- [Efficiency](/topics/efficiency.md)
- [Model compression](/topics/model-compression.md)
- [Economic impacts](/topics/economic-impacts.md)

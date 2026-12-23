---
type: Paper Section
title: "C.7 Efficiency (part 2 of 2)"
description: "HELM, C General metrics › C.7 Efficiency (part 2 of 2), p. 139."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["C General metrics", "C.7 Efficiency"]
pages: [139, 139]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=139"
    title: "Holistic Evaluation of Language Models, p. 139"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# C.7 Efficiency (part 2 of 2)

*Holistic Evaluation of Language Models › C General metrics › C.7 Efficiency · p. 139*

[p. 139]

**BLOOM.** We note that the authors of Bloom are still calculating carbon emissions, in the interim we use an estimation method aligned with the above approaches. Bloom took roughly 117 days to train the model on 384 A100s. The model was trained in France with an average carbon intensity of 64 gCO2 per kWh in 2020.

×.4 kW TDP × 1.1 PUE ≈ 474.4 MWh ×64 gCO2 per kWh ≈ 30.4 mtCO2

**Caveats.** Since many details are missing to estimate the true power draw and there are significant difficulties in achieving accurate estimates, the figures here should only be thought of as a rough estimate. We encourage authors going forward to report closer to true estimates of carbon emissions by recording energy draw directly using accelerator counters. We also note that ours may be an underestimate since we have no information on CPUs used, which also contribute to energy consumption (even though the PUE factor is meant to capture this). Finally, we do not consider the life-cycle environmental impacts of chip manufacturing itself.

## Links

- Previous part: [C.7 Efficiency (part 1)](/papers/helm/c-7-efficiency-part-1.md)
- Next section: [D.1 Robustness](/papers/helm/d-1-robustness.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)

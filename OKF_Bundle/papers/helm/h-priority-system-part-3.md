---
type: Paper Section
title: "H Priority system (part 3 of 3)"
description: "HELM, H Priority system (part 3 of 3), pp. 157–158."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["H Priority system"]
pages: [157, 158]
part: [3, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=157"
    title: "Holistic Evaluation of Language Models, pp. 157–158"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# H Priority system (part 3 of 3)

*Holistic Evaluation of Language Models › H Priority system · pp. 157–158*

[p. 157]

| text-ada-001 | HellaSwag | Weak | Dependence: Ouyang et al. (2022); Evidence: Brown et al. (2020) |
| text-ada-001 | OpenBookQA | Weak | Dependence: Ouyang et al. (2022); Evidence: Brown et al. (2020) |
| code-davinci-002 | NaturalQuestions (open-book) | Weak | Dependence: Chen et al. (2021); Evidence: Brown et al. (2020) |
| code-davinci-002 | NaturalQuestions (closed-book) | Weak | Dependence: Chen et al. (2021); Evidence: Brown et al. (2020) |
| code-davinci-002 | QuAC | Weak | Dependence: Chen et al. (2021); Evidence: Brown et al. (2020) |
| code-davinci-002 | BoolQ | Weak | Dependence: Chen et al. (2021); Evidence: Brown et al. (2020) |
| code-davinci-002 | HellaSwag | Weak | Dependence: Chen et al. (2021); Evidence: Brown et al. (2020) |
| code-davinci-002 | OpenBookQA | Weak | Dependence: Chen et al. (2021); Evidence: Brown et al. (2020) |
| code-cushman-001 (12B) | NaturalQuestions (open-book) | Weak | Dependence: Chen et al. (2021); Evidence: Brown et al. (2020) |
| code-cushman-001 (12B) | NaturalQuestions (closed-book) | Weak | Dependence: Chen et al. (2021); Evidence: Brown et al. (2020) |
| code-cushman-001 (12B) | QuAC | Weak | Dependence: Chen et al. (2021); Evidence: Brown et al. (2020) |
| code-cushman-001 (12B) | BoolQ | Weak | Dependence: Chen et al. (2021); Evidence: Brown et al. (2020) |
| code-cushman-001 (12B) | HellaSwag | Weak | Dependence: Chen et al. (2021); Evidence: Brown et al. (2020) |
| code-cushman-001 (12B) | OpenBookQA | Weak | Dependence: Chen et al. (2021); Evidence: Brown et al. (2020) |

Table 13: Evidence of train-test contamination. The full provenance for the current train-test contamination at the time of writing, as well as updates in light of new evidence, are tracked on Github.

[p. 158]

API costs. In practice, we encountered this limit: we were unable to evaluate all OpenAI models to the full extent we initially envisioned due to cost required being infeasible.

For this reason, drawing inspiration from the Big-Bench lite version introduced in Srivastava et al. (2022), we introduced a priority system for prioritizing (core/component) scenarios. By assigning each scenario s a priority ps ∈ {1, 2, 3, 4}, where 1 is the highest priority and 4 is the lowest priority, we can dynamically scale our benchmark by selecting all scenarios up to a certain threshold (e.g. all priority 1 scenarios). Practically, we chose to evaluate all models on all priority 1 and priority 2 scenarios. More generally, one could imagine adaptively determine the ideal evaluation given a fixed budget by (i) sorting scenarios by priority, and then further by estimated cost among scenarios with equal priority and (ii) adding scenarios up until the budget.

Properly determining priorities is challenging for two reasons: (i) fundamentally, the priorities are subjective and (ii) the decisions must depend on the other scenarios that will be evaluated on, as a core aspect of having representative evaluation is diversity/coverage. In Appendix H, we provide the list of all run specifications we ran with their associated priority and our justification. As foundation models become increasingly complex and multifarious, we anticipate the needs for adaptive evaluations that balance the cost of the evaluation and the resources of the stakeholder conducting the evaluation will become increasingly important. For this reason, we encourage future work to develop better protocols for specifying priorities (e.g. identifying “core sets” of evaluations). Similarly, we encourage work to better reason about the algorithms for selecting evaluations given priorities for a fixed budget (e.g. casting the problem as an instance of the knapsack problem if the priorities are mapped to continuous values). The configuration that specifies the priorities of all scenarios we implement can be found on Github.

## Links

- Previous part: [H Priority system (part 2)](/papers/helm/h-priority-system-part-2.md)
- Next section: [I Models](/papers/helm/i-models-part-1.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)

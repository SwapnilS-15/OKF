---
type: Paper Section
title: "2.4.1 What are the current tasks?"
description: "Foundation Models report, 2 CAPABILITIES › 2.4 Reasoning and search › 2.4.1 What are the current tasks?, pp. 40–42."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["2 CAPABILITIES", "2.4 Reasoning and search", "2.4.1 What are the current tasks?"]
pages: [40, 42]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=40"
    title: "On the Opportunities and Risks of Foundation Models, pp. 40–42"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.4.1 What are the current tasks?

*On the Opportunities and Risks of Foundation Models › 2 CAPABILITIES › 2.4 Reasoning and search › 2.4.1 What are the current tasks? · pp. 40–42*

[p. 40]

Many reasoning problems pose unbounded search spaces, where systems must deal with numerous kinds of open-ended alternatives. Consider trying to prove that the angles ∠𝐵 and ∠𝐶 are equal for an isosceles triangle △𝐴𝐵𝐶 with 𝐴𝐵 = 𝐴𝐶 (Figure 9). A system can perform any number of actions at each step of reasoning. For instance, the system could add a new auxiliary point with an arbitrary construction, say a perpendicular line, a parallel line, or a tangent circle, and the search space only grows larger as the diagram grows more complicated. One way to prove this theorem is to draw a line 𝐴𝐷 that is the angle bisector of 𝐴, and use the congruence of the two triangles △𝐴𝐵𝐷 and △𝐴𝐶𝐷 to show ∠𝐵 = ∠𝐶, but how can systems find this without extensive search?

More generally, a mathematician is not confined with searching in diagram constructions and Euclidean theorems: mathematicians can apply a vast number of theorems from various branches

[p. 41]

Fig. 10. Left: A reaction route for 1,6-Heptadiene-3,5-dione predicted by machine learning-based drug

retrosynthesis planner AiZynthFinder [Genheden et al. 2020; Yoshikawa et al. 2021]. **Right:** A sample proof tree in propositional logic where the formulas outlined in green represent axioms. Although they arise from different domains, both trees are structurally the same.

of mathematics, make high-level conjectures, formalize new mathematical concepts, or find counterexamples. This contrasts with more structured AI challenges such as the game of Go, whose search space is considered much smaller.

Besides theorem proving, many real-world problems deal with unbounded search spaces, such as program synthesis [Gulwani et al. 2017], drug discovery [Drews 2000], chemical synthesis [Segler et al. 2018], computer-aided design [Haigh 1985], combinatorial optimization [Bengio et al. 2021], and more. These reasoning problems tend to exhibit similar structure, like the bijection between retrosynthesis in drug discovery and theorem proving in propositional logic, illustrated in Figure 10: in both problems, one is building a tree of synthesis, whose nodes are chemical products on the one side and propositions on the other, and the leaf nodes are the products on the one side, and end axioms on the other. In these problems, a simulated environment is often provided, which allows a solver to run several search threads towards building the solution tree. The simulator often provides intermediate feedback, say, informing the solver with the remaining propositions to establish before the proof is considered complete. The solver in turn needs to select the most promising search thread and proceed based on the intermediate feedback.

Recently, there has been a surge of interest in applying learning-based approaches to tackle reasoning problems. To overcome the unbounded search space challenge, researchers first started with a constrained search space to make the problem tractable [Huang et al. 2018; Bansal et al. 2019]. But such approaches suffered from the limited kinds of actions the solver could issue. For example, the solver could only apply theorems from a known database to prove the target theorem, instead of synthesizing novel theorems and lemmas. Because large language models offered a generic way of modeling the output space as a sequence, they quickly became a more favorable choice, allowing the generation of arbitrary kinds of actions. Researchers have applied these language model-based approaches to various applications, such as predicting protein structures [Senior et al. 2020], proving formal theorems [Polu and Sutskever 2020; Han et al. 2021], conjecturing theorems [Urban and

17Less than the number of grid points on the Go board (i.e., 361 actions for a 19×19 board).

[p. 42]

Jakubuv 2020; Rabe et al. 2021; Li et al. 2021b], synthesizing programs from natural language [Chen et al. 2021f; Ling et al. 2016], repairing, generating and understanding code [Yasunaga and Liang 2021; Lu et al. 2021b; Guo et al. 2020; Svyatkovskiy et al. 2020; Kim et al. 2021b; Zügner et al. 2021]. It has also been shown that scaling model size significantly improves reasoning capabilities [Polu and Sutskever 2020], and furthermore standard techniques from language modelling, such as pretraining, can also greatly improve performance on these tasks [Rabe et al. 2021; Polu and Sutskever 2020].

## Links

- Parent section: [2.4 Reasoning and search](/papers/foundation-models/2-4-reasoning-and-search.md)
- Previous section: [2.4 Reasoning and search](/papers/foundation-models/2-4-reasoning-and-search.md)
- Next section: [2.4.2 What’s the role of foundation models?](/papers/foundation-models/2-4-2-whats-the-role-of-foundation-models.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)

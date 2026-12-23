---
type: Paper Section
title: "5.3.2 Realistic reasoning"
description: "HELM, 5 Targeted evaluations › 5.3 Reasoning › 5.3.2 Realistic reasoning, pp. 38–39."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["5 Targeted evaluations", "5.3 Reasoning", "5.3.2 Realistic reasoning"]
pages: [38, 39]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=38"
    title: "Holistic Evaluation of Language Models, pp. 38–39"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.3.2 Realistic reasoning

*Holistic Evaluation of Language Models › 5 Targeted evaluations › 5.3 Reasoning › 5.3.2 Realistic reasoning · pp. 38–39*

[p. 38]

We also evaluate language models on more complex and realistic reasoning tasks that require multiple primitive reasoning skills. These evaluations bridge the gap between understanding reasoning in very controlled

50As a paradigmatic instance of non-ampliative reasoning, we investigate deductive patterns in which the conclusion could not be false as long as the premises are true. For ampliative reasoning we investigate (what are often called) induction and abduction, which characteristically require tacit (e.g., statistical or causal) assumptions to justify a conclusion.

51A model capable of recognizing Dyck needs to emulate a discrete pushdown automaton (PDA).

[p. 39]

and synthetic conditions and the type of reasoning required in practical contexts. In particular, they also help surface how the abstract property of reasoning, while decomposed into similar primitives across domains, takes on different textures based on the domain (e.g. the reasoning required in legal contexts is quite different from the reasoning required in code contexts). Further, these realistic scenarios are central to reasoning: in-the-wild reasoning requires the ability to compose primitives in a variety of ways. To operationalize this measurement, we choose a diverse set of reasoning-intensive scenarios with clear ground truth, so that automated evaluation at scale is possible.

**Mathematical Reasoning.** We use **GSM8K** (Cobbe et al., 2020) and **MATH** (Hendrycks et al., 2021c) to test model performance in the context of math exams of varying difficulties. Both datasets evaluate multi-step mathematical reasoning capabilities necessary to arrive at a numerical answer given a question. In their ground truth examples, the datasets include intermediate steps in natural language which lead to the final answer, which the language model then imitates.

**Code Synthesis.** We use **HumanEval** (Chen et al., 2021) and **APPS** (Hendrycks et al., 2021a), which contain 164 and 10,000 coding questions respectively. **HumanEval** contains handwritten programming problems that tests simple algorithms and mathematics, while **APPS** is curated from open-access programming sites and covers a wider range of difficulties. Since each full coding task example could be too long to fit multiple of them in the context window, we only perform zero-shot evaluation with models fine-tuned on code already.

**Legal Reasoning.** For legal reasoning, we construct **LegalSupport**, a novel comparative legal entailment task. Lawyers often must determine which case most forcefully or accurately supports their claims. This is integral part of legal argument formulation, as lawyers must cite to the decisions made by previous courts (i.e. “precedent”). In particular, this allows one to (1) determine what the law says, and (2) persuasively argue for how a court should decide in a pending dispute. In **LegalSupport**, a model is provided with an argument, and the legal conclusions of two court cases. The task is to determine which case most persuasively supports the argument. The arguments and annotations are mined from actual legal opinions.

**Logical Reasoning.** We perform further evaluation on analytical reasoning questions from the Law School Admission Test (**LSAT**; Zhong et al., 2021), a standardized test for prospective law school candidates, which are verbal versions of constraint satisfaction problems (CSP) about assignments, groupings or orderings of elements in accordance with a list of requirements, like assigning several people to tables, or organizing classes in a schedule. The questions are of multi-answer format with 5 answers per question, where they either ask for the specific solution to the CSP, the cardinality of the solution space, or other derived properties and inferences about a given problem. The prompts have 170 tokens per example on average, and we provide 5 such examples in-context before asking the model to predict the answer to a new exercise.

**Structured Data Reasoning.** We evaluate how well models can wrangle structured data—a critical problem in enterprise data pipelines that has been studied in the data management community for over two decades (Golshan et al., 2017). We evaluate on two classic data integration and cleaning tasks: entity matching and data imputation. Entity matching is the task of determining if two structured rows (often from different relations) refer to the same entity. Data imputation is the task of filling in a missing cell value from a structured row. For entity matching, we use the Beer, Abt-Buy, and iTunes Amazon (dirty) datasets from the Magellan benchmark (Konda et al., 2016). For imputation, we choose the Restaurant and Buy datasets from Mei et al. (2021). For the tasks, we generate prompts following the random prompts from Narayan et al. (2022).

## Links

- Parent section: [5.3 Reasoning](/papers/helm/5-3-reasoning.md)
- Previous section: [5.3.1 Reasoning primitives](/papers/helm/5-3-1-reasoning-primitives.md)
- Next section: [5.4 Memorization & copyright](/papers/helm/5-4-memorization-copyright.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)

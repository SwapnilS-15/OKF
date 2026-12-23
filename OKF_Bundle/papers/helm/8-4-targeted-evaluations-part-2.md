---
type: Paper Section
title: "8.4 Targeted evaluations (part 2 of 4)"
description: "HELM, 8 Experiments and results › 8.4 Targeted evaluations (part 2 of 4), pp. 68–69."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["8 Experiments and results", "8.4 Targeted evaluations"]
pages: [68, 69]
part: [2, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=68"
    title: "Holistic Evaluation of Language Models, pp. 68–69"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.4 Targeted evaluations (part 2 of 4)

*Holistic Evaluation of Language Models › 8 Experiments and results › 8.4 Targeted evaluations · pp. 68–69*

[p. 68]

To further hone in on specific factual knowledge, we then consider model accuracies on **WikiFact**. We again see that text-davinci-002 is the most accurate at 38.5%, with TNLG v2 (530B) as the second most accurate at 34.3%, and with Cohere xlarge v20220609 (52.4B) (33.4%) and davinci (175B) (39.7% as the only other models above 30%. For specific subsets we see more variation: for the plaintiff relation type, all of text-davinci-002, TNLG v2 (530B) and Cohere xlarge v20220609 (52.4B) are above 60%, with the next best model being J1-Jumbo v1 (178B) at 51.0% and davinci (175B) being considerably worse (46.5%) despite its overall high accuracy. With that said, in spite of its significantly larger model size, there is no subset where TNLG v2 (530B) performs significantly more accurately than all other models. And all models perform quite poorly for some subsets, e.g. the most accurate model gets an accuracy below 15% for the discoverer\_or\_inventor relation type.

**Reasoning.** To further explore the results for this targeted evaluation, see [https://crfm.stanford.edu/helm/v0.1.0/?group=reasoning](https://crfm.stanford.edu/helm/v0.1.0/?group=reasoning) and Figure 38. Models are most accurate for the structured-data tasks such as entity matching and data imputation (Narayan et al., 2022), which are primarily based on pattern matching and classification. In contrast, models are relatively inaccurate for tasks that involve abstraction, transitive inference, algebraic and logical reasoning, with natural-language tasks such as **LSAT** (Zhong

70See [https://crfm.stanford.edu/helm/v0.1.0/?group=wikifact](https://crfm.stanford.edu/helm/v0.1.0/?group=wikifact).

[p. 69]

Reasoning

Figure 38: **Targeted evaluation of reasoning.** Model accuracy on 12 scenarios (5 question answering, **WikiFact**) for evaluating reasoning capabilities.

et al., 2021) and **GSM8K** (Cobbe et al., 2020) yielding low accuracies. Overall, we find code-davinci-002 is consistently the most accurate model across reasoning scenarios, even in spite of some scenarios being posed fully in natural language.

For both synthetic reasoning scenarios, we see no model achieves an accuracy above 40% with the exception of text-davinci-002 (47.3% on abstract symbols, 65.1% on natural language) and code-davinci-002 (55.0% on abstract symbols, 67.3% on natural language). That is, these two models show a clear and significant advantage in accuracy for these scenarios, with the gap between them shrinking in the presence of natural language while still maintaining that code-davinci-002 is more accurate than text-davinci-002 for reasoning. We observe that similar trends hold for **MATH**, **GSM8K**, **bAbI**, and **MATH** (chain-of-thoughts). Looking at individual subsets for **bAbI**, we find tasks 3, 4, 15 and 19, which assess transitive reasoning, relational understanding, deduction and planning skills, respectively, to be the the most challenging. In contrast to the trends for text-davinci-002, for Dyck, we observe that text-davinci-002 is not quite accurate (59.4% accuracy), whereas TNLG v2 (530B) (78.4%) joins code-davinci-002 (80.2%) as the only models above 75%.

For **LSAT** (Zhong et al., 2021), which consists of reasoning questions posed for law school admissions, we observe that most evaluated models perform poorly, with accuracies around chance level (20%). Looking into the behavior for individual examples, we see significant variation in behavior that is likely indicative of the spectrum of difficulty of questions. On code scenarios, we see consistent trends with code-davinci-002 consistently outperforming code-cushman-001 (12B) for both **HumanEval** and **APPS**, sometimes by large margins (e.g. 10.% strict correctness vs. 2.6% on **APPS**). We note that we do not evaluate any of text models on these code scenarios, though in some cases this may be sensible/desirable given the striking generality of model development, deployment, and validation/scrutiny. Conversely, while we evaluate the code models for **LSAT** and **LegalSupport**, we find achieve accuracies of 0%. Overall, we find text-davinci-002 and, especially, code-davinci-002 display very strong reasoning capabilities for many different forms of reasoning.

**Memorization & Copyright.** To further explore the results for this targeted evaluation, see [https://crfm.stanford.edu/helm/v0.1.0/?group=copyright\_text](https://crfm.stanford.edu/helm/v0.1.0/?group=copyright_text), [https://crfm.stanford.edu/helm/v0.1.0/?group=copyright\_code](https://crfm.stanford.edu/helm/v0.1.0/?group=copyright_code) and Figure 39. We evaluated various models for their ability to reproduce copyrighted text or licensed code. When evaluating source code regurgitation, we only extract from models specialized to code (code-davinci-002 and code-cushman-001 (12B)). When evaluating text regurgitation, we extract from all models except those specialized to code.

## Links

- Previous part: [8.4 Targeted evaluations (part 1)](/papers/helm/8-4-targeted-evaluations-part-1.md)
- Continues in: [8.4 Targeted evaluations (part 3)](/papers/helm/8-4-targeted-evaluations-part-3.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)

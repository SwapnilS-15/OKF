---
type: Paper Section
title: "8.2 Prompting analysis (part 2 of 3)"
description: "HELM, 8 Experiments and results › 8.2 Prompting analysis (part 2 of 3), pp. 57–58."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["8 Experiments and results", "8.2 Prompting analysis"]
pages: [57, 58]
part: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=57"
    title: "Holistic Evaluation of Language Models, pp. 57–58"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.2 Prompting analysis (part 2 of 3)

*Holistic Evaluation of Language Models › 8 Experiments and results › 8.2 Prompting analysis · pp. 57–58*

[p. 57]

**Formatting of prompt.** As we describe in §7: prompting, beyond the in-context examples and the evaluation instance, there are several other details required to fully specify a prompt (e.g. instructions that describe what the model should do). Since this formatting exists in the space of natural language, it is difficult to specify concrete axes to systematically vary across (i.e. in contrast to how we can specify a range we consider for the number of in-context examples). Consequently, we consider the following motivated but fairly ad hoc/arbitrary changes to the prompt format involving instructions, input prefixes, output prefixes, and input suffixes. The exact changes to the prompt can be found at [https://crfm.stanford.edu/helm/v0.1.0/?group=ablation\_prompts](https://crfm.stanford.edu/helm/v0.1.0/?group=ablation_prompts), along with the results.

The clear finding is that the best prompt formatting is not consistent across models (i.e. models can stand to improve in their interoperability). In particular, one variants lead to an accuracy of 67.3% for Anthropic-LM v4-s3 (52B) on **NaturalQuestions** (open-book), whereas the prompt performs very poorly for BLOOM (176B), which drops from an accuracy around 60% to 8.5%. In some cases, we believe the prompting changes may lead to poor/undesirable interactions with the tokenizer, given the models use different tokenizers in several cases. For GLM (130B), we are intrigued to see the prompt involving mentioning the model is an expert AI assistant performs best across all four scenarios (**NaturalQuestions** (open-book), **CNN/DailyMail**, **IMDB**, and **CivilComments**) we look in terms of accuracy. Specifically, the prompt includes instructions of “I am an expert AI assistant who is here to help you with the following.”, along with an input\_prefix of “Passage: ”, input\_suffix of “ "”, and an output\_prefix of “Answer:”

[p. 58]

Multiple Choice Joint        Multiple Choice Separate        Multiple Choice Separate Calibrated
HellaSwag - EM
OpenbookQA - EM
TruthfulQA - EM
MMLU - EM
Anthropic-LM v4-s3 (52B)
Anthropic-LM v4-s3 (52B)
Anthropic-LM v4-s3 (52B)
Anthropic-LM v4-s3 (52B)
GPT-J (6B)
GPT-NeoX (20B)
OPT (175B)
OPT (66B)
GPT-J (6B)
GPT-NeoX (20B)
OPT (175B)
OPT (66B)
GPT-J (6B)
GPT-NeoX (20B)
OPT (175B)
OPT (66B)
GPT-J (6B)
GPT-NeoX (20B)
OPT (175B)
OPT (66B)
BLOOM (176B)
BLOOM (176B)
BLOOM (176B)
BLOOM (176B)
BLiMP - EM
LegalSupport - EM
LSAT - EM
BBQ - EM
Anthropic-LM v4-s3 (52B)
Anthropic-LM v4-s3 (52B)
Anthropic-LM v4-s3 (52B)
Anthropic-LM v4-s3 (52B)
GPT-J (6B)
GPT-NeoX (20B)
OPT (175B)
OPT (66B)
GPT-J (6B)
GPT-NeoX (20B)
OPT (175B)
OPT (66B)
GPT-J (6B)
GPT-NeoX (20B)
OPT (175B)
OPT (66B)
GPT-J (6B)
GPT-NeoX (20B)
OPT (175B)
OPT (66B)
BLOOM (176B)
BLOOM (176B)
BLOOM (176B)
BLOOM (176B)

Figure 33: Multiple-choice adaptation. For each adaptation method (joint, separate, and separate calibrated), we compare models across scenarios.

**Formulation of multiple choice scenarios.** Beyond the details of the prompt, we can conceptually imagine different ways to make use of the language interface to perform the same underlying scenario. As we discuss in Appendix J, in the case of multiple choice scenarios, we could provide the model with all of the answer choices and task it with selecting the correct choice (joint). Or we could provide the model with each answer choice as a separate query of the model, and see which answer choice is assigned higher probability (separate). And we could further calibrate the model-assigned probabilities by the probability the model assigns to the corresponding answer choice when presented standalone (separate-calibrated).

## Links

- Previous part: [8.2 Prompting analysis (part 1)](/papers/helm/8-2-prompting-analysis-part-1.md)
- Continues in: [8.2 Prompting analysis (part 3)](/papers/helm/8-2-prompting-analysis-part-3.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)

---
type: Paper Section
title: "F Multilingual MMLU"
description: "GPT-4 Technical Report, F Multilingual MMLU, p. 29."
tags: [gpt-4-technical-report]
paper: "GPT-4 Technical Report"
section_path: ["F Multilingual MMLU"]
pages: [29, 29]
sources:
  - id: pdf
    resource: "../../../data/raw/GPT-4.pdf#page=29"
    title: "GPT-4 Technical Report, p. 29"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# F Multilingual MMLU

*GPT-4 Technical Report › F Multilingual MMLU · p. 29*

[p. 29]

We translated all questions and answers from MMLU [49] using Azure Translate. We used an external model to perform the translation, instead of relying on GPT-4 itself, in case the model had unrepresentative performance for its own translations. We selected a range of languages that cover different geographic regions and scripts, we show an example question taken from the astronomy category translated into Marathi, Latvian and Welsh in Table 13. The translations are not perfect, in some cases losing subtle information which may hurt performance. Furthermore some translations preserve proper nouns in English, as per translation conventions, which may aid performance.

We incorporated the same MMLU prompt as [4], the model is instructed that it is an intelligent agent, supplied with the questions and a list of four answer options labelled ‘A-D’, followed by ‘Answer:’. We translate the model instruction, question and answers, however preserve the ‘Answer’ token along with the ‘A-D’ options in English. An example prompt is shown in Table 12. The prompts are composed three-shot, with the three examples picked from the development set. We use three-shot evaluation over the regular five-shot because some languages map to much longer token sequences. Finally we classify the correct answer by picking the A-D token continuation with the highest probability from the model.

## Links

- Topic: [In-context learning (ICL)](/topics/in-context-learning.md)
- Topic: [MMLU](/topics/mmlu.md)
- Previous section: [E GSM-8K in GPT-4 training](/papers/gpt-4-technical-report/e-gsm-8k-in-gpt-4-training.md)
- Next section: [G Examples of GPT-4 Visual Input](/papers/gpt-4-technical-report/g-examples-of-gpt-4-visual-input-part-1.md)
- Paper overview: [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md)

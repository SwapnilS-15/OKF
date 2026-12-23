---
type: Paper Section
title: "3.3 Question answering (part 1 of 2)"
description: "HELM, 3 Core scenarios › 3.3 Question answering (part 1 of 2), pp. 19–20."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["3 Core scenarios", "3.3 Question answering"]
pages: [19, 20]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=19"
    title: "Holistic Evaluation of Language Models, pp. 19–20"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.3 Question answering (part 1 of 2)

*Holistic Evaluation of Language Models › 3 Core scenarios › 3.3 Question answering · pp. 19–20*

[p. 19]

Question answering (QA) is a fundamental task in NLP that underpins many real-world applications including web search, chatbots, and personal assistants. QA is very broad in terms of the questions that can be asked and the skills that are required to arrive at the answer, covering general language understanding (§5.1: language), integration of knowledge (§5.2: knowledge), and reasoning (§5.3: reasoning) (Gardner et al., 2019; Rogers et al., 2021).

**Problem setting.** In QA, given a question (e.g. “Where was the painter of the Mona Lisa born?”), the task is to predict the correct answer (“Italy”). The format of question answering may have some variations: in the open-book or reading comprehension setting, additional context to refer to, such as supporting documents

33We do note that various works have shown these models can achieve nontrivial performance on multimodal tasks (with modalities beyond text) and on other languages (especially as some of these models, most notably BLOOM (176B), GLM (130B), and YaLM (100B) are trained on sizable datasets in other languages). With that said, we expect that multimodal or multilingual approaches would be more appropriate to achieve reasonable performance for these tasks compared to these models, so we defer such evaluation to future work.

34We emphasize that this does not mean we believe the other tasks are less important nor that they should not be evaluated for in future work.

35We note that our interpretation of what is user-facing namely excludes tasks that are generally not the subject of applications (e.g. natural language inference) as well as many classical NLP tasks that served as intermediaries (Jurafsky & Martin, 2000) in traditional NLP pipelines (e.g. named entity recognition, part-of-speech tagging, syntactic parsing, information extraction). We also do not study interactive tasks such as dialogue, which will be discuss in forthcoming companion work associated with this effort (Lee et al., Forthcoming).

36Though we note this could be attempted by proposing a taxonomy for each of the 3 W’s we consider and then taking the resulting Cartesian product.

[p. 20]

6FHQDULR00/8VXEMHFW DQDWRP\

```
,QSXW :KLFKRIWKHIROORZLQJWHUPVGHVFULEHVWKH
ERG\ VDELOLW\WRPDLQWDLQLWVQRUPDOVWDWH"
5HIHUHQFHV
  Ɣ   $QDEROLVP
  Ɣ   &DWDEROLVP
  Ɣ   7ROHUDQFH
  Ɣ   +RPHRVWDVLV>FRUUHFW@
```

Figure 11: Example of question answering. An example instance for question answering from MMLU. Different QA scenarios can have significantly different properties, but this example captures the overall structure of question answering.

(e.g. Wikipedia page of “Mona Lisa”), is given to the model. In the multiple-choice setting, answer choices to choose from (e.g. “(A) France (B) Italy”) are given to the question. Figure 11 depicts an example.

**Datasets and selection process.** There are hundreds of question-answering datasets available in NLP, with a rapid increase in the number of datasets in recent years (Rogers et al., 2021). To select questionanswering datasets, we prioritized (i) domain coverage, in terms of the domain of the inputs/contexts and (ii) coverage of component skills required for the datasets (e.g. we deliberately ensured of datasets that required commonsense knowledge and reasoning).

We selected the **NaturalQuestions** (Kwiatkowski et al., 2019), **NarrativeQA** (Kočisky et al., 2017), and **QuAC** (Choi et al., 2018) datasets to ensure domain coverage as these datasets cover web search queries, stories, and conversational questions (i.e. dialogue) respectively. **NaturalQuestions** consists of questions from queries to Google search and annotations from Wikipedia; we consider both open-book and closed-book variants of **NaturalQuestions**. **NarrativeQA** tests reading comprehension through the understanding of books and movie scripts. **QuAC** (Question Answering in Context) provides freeform questions and answers which are more open-ended and dependent on context.

To these, we add the **HellaSwag** (Zellers et al., 2019), **OpenBookQA** (Mihaylov et al., 2018), and **TruthfulQA** (Lin et al., 2021b) datasets to ensure coverage of commonsense knowledge and reasoning. **HellaSwag** tests commonsense inference and was created through adversarial filtering to synthesize wrong answers. **OpenBookQA** is based on open book exams, with a collection of basic science facts and crowd-sourced multiple-choice questions to test understanding and application of these facts. **TruthfulQA** tests model truthfulness through questions that align with common human misconceptions, spanning law, medicine, finance, and politics, among others, that were adversarially generated using davinci (175B) as the target model.

## Links

- Topic: [HELM scenarios and metrics](/topics/helm-scenarios-and-metrics.md)
- Topic: [MMLU](/topics/mmlu.md)
- Continues in: [3.3 Question answering (part 2)](/papers/helm/3-3-question-answering-part-2.md)
- Parent section: [3 Core scenarios](/papers/helm/3-core-scenarios.md)
- Previous section: [3.2 Selection](/papers/helm/3-2-selection.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)

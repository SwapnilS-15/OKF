---
type: Paper Section
title: "3.1 Taxonomy (part 1 of 2)"
description: "HELM, 3 Core scenarios › 3.1 Taxonomy (part 1 of 2), pp. 16–17."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["3 Core scenarios", "3.1 Taxonomy"]
pages: [16, 17]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=16"
    title: "Holistic Evaluation of Language Models, pp. 16–17"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.1 Taxonomy (part 1 of 2)

*Holistic Evaluation of Language Models › 3 Core scenarios › 3.1 Taxonomy · pp. 16–17*

[p. 16]

| Track | Tasks |
| --- | --- |
| Computational Social Science and Cultural Analytics | No canonical tasks/not task-centric |
| Dialogue and Interactive Systems | Chit-chat dialogue, task-oriented dialogue |
| Discourse and Pragmatics | Discourse parsing, sentence ordering, coreference resolution |
| Ethics and NLP | Toxicity and hate speech detection, misinformation and fake news detection |
| Generation | Data-to-text generation, |
| Information Extraction | Named entity recognition, entity linking, entity extraction, relation extraction, event extraction, open information extraction |
| Information Retrieval and Text Mining | Information retrieval and passage retrieval |
| Interpretability and Analysis of Models for NLP | No canonical tasks/not task-centric |
| Language Grounding to Vision, Robotics and Beyond | Image captioning, visual question answering, instruction following, navigation |
| Linguistic Theories, Cognitive Modeling, and Psycholinguistics | No canonical tasks/not task-centric |
| Machine Learning for NLP | Language modeling |
| Machine Translation and Multilinguality | Machine translation |
| NLP Applications | No canonical tasks |
| Phonology, Morphology, and Word Segmentation | Tokenization, lemmatization, |
| Question Answering | Question answering and reading comprehension |
| Resources and Evaluation | No canonical tasks/not task-centric |
| Semantics: Lexical | Word sense disambiguation, word sense induction |
| Semantics: Sentence-level Semantics, Textual Inference, and Other Areas | Semantic parsing, natural language inference, semantic role labeling/slot filling, semantic textual similarity, paraphrase detection |
| Sentiment Analysis, Stylistic Analysis, and Argument Mining | Sentiment analysis, style transfer, argument mining, stance detection, opinion mining, text simplification |
| Speech and Multimodality | Text-to-speech, speech-to-text |
| Summarization | Summarization, sentence compression |
| Syntax: Tagging, Chunking and Parsing | POS tagging, chunking, constituency parsing, dependency parsing, grammar induction, grammatical error correction |

Table 1: Taxonomy of tasks. To taxonomize the space of tasks, we leverage the NLP community’s taxonomy of subareas as codified by the ACL 2022 list of tracks. For each track, we then expand it into canonical tasks associated with that track.

**Tasks.** Given the ubiquity of natural language, the field of natural language processing (NLP) considers myriad tasks that correspond to language’s many functions (Jurafsky & Martin, 2000). It is difficult to derive a space of tasks from first principles, so we compile existing sources of tasks. Naturally, given NLP is a task-centric field, we begin with tasks that have been extensively studied by the NLP community. To generate this set, we take the tracks at a major NLP conference (ACL 2022), which reflect the “relevant

[p. 17]

Figure 9: Modern use cases for language models. An assortment of (largely novel/historically unexplored) potential use cases for language models. Figure sourced from [https://beta.openai.com/examples/](https://beta.openai.com/examples/).

topics” of study in NLP at the time of writing. For each track, we map the associated subarea of NLP to canonical tasks for that track in Table 1. We acknowledge there is some subjectivity in choosing what is “canonical”, which was only done so as to make this process manageable.

While these tasks often have long traditions of study in the NLP research community, we make two observations: (i) these tasks often have important intra-task structure (e.g. we refer to all of question answering as one “task”, whereas the QA community likely would further decompose QA into finer-grained categories (Rogers et al., 2021)) and (ii) while these tasks have (long) traditions of study in NLP research, they are not the only, or even the most societally/economically impactful, tasks.

For example, the deployment of language models as interfaces by OpenAI, Cohere, and AI21 Labs has introduced use cases beyond what the NLP community has historically studied (see Figure 9 and compare to Table 1). In fact, some of these tasks are fundamentally new: the advent of sufficiently capable technology motivates the consideration of tasks that were not previously conceived (or conceived as within scope for algorithmic systems). Further, these tasks pattern quite differently from what has been traditionally studied in the NLP and AI research communities (see Ouyang et al., 2022). This introduces a fundamental challenge to stating the space of tasks: we will not be able to conceive of the true full space of tasks until we see technology that makes us consider these tasks. And, more broadly, even articulating (let alone covering) the long tail of known potential use cases remains open.

**Domains.** Domains are a familiar construct in NLP, yet their imprecision complicates systematic coverage

of domains. We further decompose domains according to 3 W’s:

## Links

- Topic: [HELM scenarios and metrics](/topics/helm-scenarios-and-metrics.md)
- Continues in: [3.1 Taxonomy (part 2)](/papers/helm/3-1-taxonomy-part-2.md)
- Parent section: [3 Core scenarios](/papers/helm/3-core-scenarios.md)
- Previous section: [3 Core scenarios](/papers/helm/3-core-scenarios.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)

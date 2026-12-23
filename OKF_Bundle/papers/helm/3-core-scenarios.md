---
type: Paper Section
title: "3 Core scenarios"
description: "HELM, 3 Core scenarios, pp. 15–16."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["3 Core scenarios"]
pages: [15, 16]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=15"
    title: "Holistic Evaluation of Language Models, pp. 15–16"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3 Core scenarios

*Holistic Evaluation of Language Models › 3 Core scenarios · pp. 15–16*

[p. 15]

We taxonomize scenarios as shown in Figure 8 based on (i) a task (e.g. question answering, summarization), which characterizes what we want a system to do; (ii) a domain (e.g. a Wikipedia 2018 dump), which

[p. 16]

Task      What     Who    When
Language
Natural
Question
answering    Wikipedia    Web users
English
Questions
Review
Gender
IMDB
Women
Movie
Summari
zation        2011
Finnish
Men
Product
Race
Sentiment
Black
News
Chinese
?
analysis
White
Social
Age
Pre-
Twitter
Children
Information
retrieval        ?
Swahili
Internet
Reddit
Elderly

Figure 8: Scenario structure. Scenarios are what we want the language model to do. To specify a scenario, we break it down into a task, domain, and language, further subdividing the domain into properties of the text (what), speaker (who), and the time/circumstances (when). Examples of scenarios include (question answering, (clinical notes, doctors, now), English) and (toxicity detection, (tweets, Egypt, Internet-era), Arabic).

characterizes the type of data we want the system to do well on; and (iii) the language or language variety (e.g. Spanish). Tasks, domains, and languages are not atomic or unambiguous constructs: they can be made coarser and finer, but we use them as intuitive structure for the space of scenarios. Given this structure, we deliberately select scenarios based on three overarching principles: (i) coverage of the space, (ii) minimality of the set of selected scenarios, and (iii) prioritizing scenarios that correspond to user-facing tasks. Alongside feasibility given our resources (which we explicitly acknowledge), this defines the core scenarios we evaluate on, which we will measure all metrics on. In §10.1: missing-scenarios, we highlight regions of the scenario space that we taxonomize but do not currently cover in our benchmark/scenario selection.

## Links

- Subsection: [3.1 Taxonomy](/papers/helm/3-1-taxonomy-part-1.md)
- Subsection: [3.2 Selection](/papers/helm/3-2-selection.md)
- Subsection: [3.3 Question answering](/papers/helm/3-3-question-answering-part-1.md)
- Subsection: [3.4 Information retrieval](/papers/helm/3-4-information-retrieval.md)
- Subsection: [3.5 Summarization](/papers/helm/3-5-summarization-part-1.md)
- Subsection: [3.6 Sentiment analysis](/papers/helm/3-6-sentiment-analysis.md)
- Subsection: [3.7 Toxicity detection](/papers/helm/3-7-toxicity-detection.md)
- Subsection: [3.8 Miscellaneous text classification](/papers/helm/3-8-miscellaneous-text-classification.md)
- Previous section: [2.4 Roadmap](/papers/helm/2-4-roadmap.md)
- Next section: [3.1 Taxonomy](/papers/helm/3-1-taxonomy-part-1.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)

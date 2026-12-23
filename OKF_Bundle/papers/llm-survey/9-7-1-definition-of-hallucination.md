---
type: Paper Section
title: "9.7.1 Definition of Hallucination"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.7 Hallucination › 9.7.1 Definition of Hallucination, p. 90."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.7 Hallucination", "9.7.1 Definition of Hallucination"]
pages: [90, 90]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=90"
    title: "A Survey of Large Language Models, p. 90"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.7.1 Definition of Hallucination

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.7 Hallucination › 9.7.1 Definition of Hallucination · p. 90*

[p. 90]

Early research typically defines hallucinations based on the relationship between a model’s output and the given input [1045]. In this manner, hallucinations are categorized into intrinsic hallucinations where the model’s output does not match the input text and extrinsic hallucinations where the model’s output cannot be verified against the input. However, in real-world scenarios, user inputs often do not contain reference documents, and thus existing work mainly focuses on open-domain factual hallucinations, where the model-generated content does not align with or cannot be verified by existing world knowledge [1044, 1046]. According to a recent study [1044], factual hallucinations can be further categorized into the following types:

• Entity-error hallucination. This type of hallucination refers to LLMs generating text containing incorrect entities, such as names of people, dates, locations, or objects that contradict world knowledge.

• Relation-error hallucination. This type of hallucination involves LLMs generating incorrect relationships between entities, such as inaccurate quantitative or chronological connections.

• Incompleteness hallucination. LLMs may produce incomplete outputs, especially when generating lengthy or listbased responses. This hallucination arises when LLMs are asked about aggregated facts and they fail to reserve the factual completeness.

• Outdatedness hallucination. This type of hallucination occurs when LLMs generate information that was accurate at a past time but is no longer correct at present. This issue typically arises due to that most LLMs were trained on timelimited corpora.

• Overclaim hallucination. This type of hallucination refers to cases where the statement expressed in the generated text of LLMs is beyond the scale of factual knowledge.

• Unverifiability hallucination. This hallucination refers to cases where the information produced by LLMs cannot be verified against existing information sources, making it difficult to assess its accuracy.

## Links

- Topic: [Hallucination](/topics/hallucination.md)
- Parent section: [9.7 Hallucination](/papers/llm-survey/9-7-hallucination.md)
- Previous section: [9.7 Hallucination](/papers/llm-survey/9-7-hallucination.md)
- Next section: [9.7.2 Source of Hallucination](/papers/llm-survey/9-7-2-source-of-hallucination-part-1.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

---
type: Paper Section
title: "3.1 Taxonomy (part 2 of 2)"
description: "HELM, 3 Core scenarios › 3.1 Taxonomy (part 2 of 2), pp. 17–18."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["3 Core scenarios", "3.1 Taxonomy"]
pages: [17, 18]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=17"
    title: "Holistic Evaluation of Language Models, pp. 17–18"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.1 Taxonomy (part 2 of 2)

*Holistic Evaluation of Language Models › 3 Core scenarios › 3.1 Taxonomy · pp. 17–18*

[p. 17]

1. **What** (genre): the type of text, which captures subject and register differences. Examples: Wikipedia, social media, news, scientific papers, fiction.

2. **When** (time period): when the text was created. Examples: 1980s, pre-Internet, present day (e.g. does it cover very recent data?)

3. **Who** (demographic group): who generated the data or who the data is about. Examples: Black-/White, men/women, children/elderly.

32www.2022.aclweb.org/callpapers

[p. 18]

World Languages

Figure 10: The world’s languages. Only a tiny percentage of the world’s languages are currently represented in language models. There are over 6,000 languages in the world, with estimates varying due to the inherent uncertainty of what constitutes a separate language (Nordhoff & Hammarström, 2011). This map shows the languages of the world, with each dot representing one language and its color indicating the top-level language family. Data is from Glottolog (Hammarström et al., 2021). Figure and caption sourced from Bommasani et al. (2021, §2.1).

We do not include where the text was created (e.g. country) and how it was created (e.g. hand-written, typed, transcribed from speech or sign), but these may also be relevant. Further, why the text was created is closely related to what it is. To be precise, textual data in the input to the language model (e.g. the question or the passage, if available, in question answering) and the answer (e.g. the summary in summarization) have associated domains that are not necessarily the same. For simplicity, we will assume a dataset has a single domain corresponding to properties of its inputs, though it would be more precise to consider domains associated with all aspects of the input and output.

**Languages.** The billions of people around the world speak thousands of different languages (see Figure 10). However, in AI and NLP, the vast majority of work has centered on a few high-resourced languages (e.g. English, Chinese), even including languages that have large speaker populations (e.g. there are more than 65 million speakers of Fula, a West African language, but few if any NLP resources exist for Fula; Nguer et al., 2020). With this in mind, we do not extensively taxonomize the world’s languages, as we will focus on predominantly evaluating English-only models (with a few exceptions like BLOOM (176B) that are clearly multilingual but we evaluate only for English). Consequently, we instead turn our focus to coverage of English varieties and dialects. In this regard, we note there are several axes of interest in linguistic typology and sociolinguistics; we point to Bommasani et al. (2021, §2.1) and Joshi et al. (2020) for further discussion.

## Links

- Previous part: [3.1 Taxonomy (part 1)](/papers/helm/3-1-taxonomy-part-1.md)
- Next section: [3.2 Selection](/papers/helm/3-2-selection.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)

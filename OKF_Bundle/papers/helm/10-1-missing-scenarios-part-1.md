---
type: Paper Section
title: "10.1 Missing scenarios (part 1 of 2)"
description: "HELM, 10 What is missing › 10.1 Missing scenarios (part 1 of 2), p. 78."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["10 What is missing", "10.1 Missing scenarios"]
pages: [78, 78]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=78"
    title: "Holistic Evaluation of Language Models, p. 78"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 10.1 Missing scenarios (part 1 of 2)

*Holistic Evaluation of Language Models › 10 What is missing › 10.1 Missing scenarios · p. 78*

[p. 78]

Since we define scenarios in terms of tasks, domains, and languages, we begin by considering what we miss for each of these. For tasks, we emphasize that we deliberately chose to prioritize classical user-facing tasks, but other tasks also can confer significant societal impact, even if they are not user-facing (e.g. syntactic parsing and natural language inference). Beyond this, even while our focus is oriented by societal impact in task selection, other tasks may be more discriminative in identifying specific properties, limitations, or capabilities of models (e.g. natural language inference often plays such a diagnostic role, which may also align with our component skill on linguistic capabilities. We also explicitly acknowledge certain tasks that we do not currently implement as an oversight in terms of determining what was user-facing, such as data-to-text generation which has many existing benchmarks (e.g. Gardent et al., 2017; Novikova et al., 2017).

We especially highlight how the deployment of language models is giving rise to entirely new tasks, beyond the standard purview of the NLP and AI research communities. For example, several startups such as Jasper.AI and Copy.AI are deploying systems for copy-writing with language models as their foundation. Even further, we are seeing the rise of new types of creative and generative applications like story and email generation (see Lee et al., 2022b; Forthcoming). We believe it is incumbent on the NLP and AI research communities to develop evaluations for these new use cases, which not only may confer economic/commercial value but societal impact going forward, as key instances where practical deployments can inform research priorities.

For domains we highlight three priorities. First, for coverage of what, i.e. the topic or genre of the text, many genres of strong practical economic and societal consequence are not covered in HELM. As examples, we highlight biomedical and clinical data, financial data, education data, and customer service, pointing to how language technologies are increasingly widespread in these sectors but we have no coverage of these anywhere in our benchmark. We do note we have some coverage of legal data via **LegalSupport**, though the realism of the entailment-based data for legal language technologies could stand to be improved (cf. Guha et al., 2022). Second, for coverage of when, i.e. the time period of the text, we highlight the contrast between the ever-changing nature of language, world, and society with the relative rigidity of many current language models in being able to update/edit knowledge (Lazaridou et al., 2021). Early efforts to create such evaluations exist such as StreamingQA (Liska et al., 2022). And symmetrically, while perhaps of less commercial utility, we have seen language models being used for inquiry in the computational social sciences and digital humanities, where evaluation of performance on historic/ancient texts may be especially pertinent (see Bamman & Burns, 2020; Yamshchikov et al., 2022). Third, for coverage of who, we note that there are many standard demographic categories within the US where we currently have no evaluation (e.g. age, socioeconomic status), and in fact the metadata (i.e. speaker demographics) required to knowingly evaluate performance for these subgroups often is unavailable (and may be in contention with speaker privacy). Beyond this, we highlight two further nuances that relate to speaker identity: (i) native vs. non-native speakers of English as well as (ii) speaker demographics that are culturally situated in English-speaking contexts beyond the US (e.g. caste in India as discussed by Sambasivan et al. (2021) and Bhatt et al. (2022)), which are of specific relevance for language sociolinguistically but are not standard US demographic groups.

To build on the considerations of speaker identity, we further note that we scoped our evaluation to English given the models we evaluate, but a clear area for improvement is coverage of other languages, as many have called for throughout the history of NLP (e.g. Bender, 2009; 2011; 2012; Joshi et al., 2020). Currently, we believe we take important strides in coverage of English varieties both in terms of varieties like African American English (mainly through **TwitterAAE** but also through data augmentations following Ziems et al. (2022)) and English spoken in different nations through **ICE**. But we emphasize that a specific place to improve is to situate these evaluations in the context of societally consequential use cases, whereas currently to ensure some coverage we are relegated to measuring performance for these varieties in language modeling

80https://www.jasper.ai/

82See [https://www.scalevp.com/blog/introducing-the-scale-generative-ai-index](https://www.scalevp.com/blog/introducing-the-scale-generative-ai-index) for more examples.

81https://www.copy.ai/

## Links

- Continues in: [10.1 Missing scenarios (part 2)](/papers/helm/10-1-missing-scenarios-part-2.md)
- Parent section: [10 What is missing](/papers/helm/10-what-is-missing.md)
- Previous section: [10 What is missing](/papers/helm/10-what-is-missing.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)

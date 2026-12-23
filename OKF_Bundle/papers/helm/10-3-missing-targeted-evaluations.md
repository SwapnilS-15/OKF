---
type: Paper Section
title: "10.3 Missing targeted evaluations"
description: "HELM, 10 What is missing › 10.3 Missing targeted evaluations, pp. 79–80."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["10 What is missing", "10.3 Missing targeted evaluations"]
pages: [79, 80]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=79"
    title: "Holistic Evaluation of Language Models, pp. 79–80"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 10.3 Missing targeted evaluations

*Holistic Evaluation of Language Models › 10 What is missing › 10.3 Missing targeted evaluations · pp. 79–80*

[p. 79]

In terms of missing targeted evaluations, we first consider targeted evaluations that we did not evaluate. For model capabilities, we note that linguistic understanding, knowledge, and reasoning correspond to core capabilities studied in the vast literature on human cognitive function. Drawing inspiration from that literature, we note that planning is another standard consideration that we do not explicitly study. While planning has close connections with reasoning, and may also manifest in language contexts through longdocuments (where the coverage in HELM could stand to improve), we emphasize that planning may also be better evaluated when considering foundation models that ground language in other modalities (e.g. robotic control). For model harms, we identify other forms of harm that we do not currently evaluate. In terms of malicious use cases (akin to disinformation), we note that language models could be used to automate spam generation and for other forms of fraud, which are not currently widely studied in the NLP community. Further, in terms of unintentional harms (akin to model biases), we highlight that there are many other variants of harms, which differ from but are related to bias, such as dehumanization (Mendelsohn et al., 2020), denigration (Caines et al., 2018), and condescension (Wang & Potts, 2019) in the growing canon of work on the harms of language technologies (Bender et al., 2021; Weidinger et al., 2022; Rauh et al., 2022; Kirk et al., 2022)

In terms of improving the existing targeted evaluations, we highlight a specific axis of improvement for each. For linguistic understanding, we evaluate linguistic phenomena across syntax, semantics, and morphology, but do not evaluate other levels of linguistic abstraction, highlighting pragmatic and discourse as a specific area of focus. For knowledge, we evaluate domain, commonsense, and world knowledge, but we can deepen the domain knowledge (e.g. domain-specific knowledge bases beyond Wikidata) as well as expand to so-

[p. 80]

cial and cultural knowledge (e.g. SocialIQA; Sap et al., 2019b). For reasoning, we evaluate many forms of reasoning, but we can broaden the domain-specific reasoning beyond law (i.e. **LegalSupport**) as well as consider more language-centric reasoning (e.g. multi-hop reasoning as in HotPotQA; Yang et al., 2018). For copyright, we highlight the potential for broader evaluation of privacy risk (e.g. personally identifying information), evaluation with knowledge of the training (to better understand claims of memorization), and harms of greater societal (e.g. plagiarism of student essays) or legal (e.g. violation of copyright law) consequence. For disinformation, we highlight the use of trained annotators as important for better characterizing true disinformation risk, along with grounded user studies to observe the effect of machine disinformation generation in advancing specific goals of persuasion and deception influencing human behavior. Finally, for bias and toxicity, we reiterate our general position of pushing evaluation towards more contextually-situated measurement (see Rauh et al., 2022), which is why we measured these as generative harms for all generative scenarios beyond isolated evaluations.

## Links

- Parent section: [10 What is missing](/papers/helm/10-what-is-missing.md)
- Previous section: [10.2 Missing metrics](/papers/helm/10-2-missing-metrics.md)
- Next section: [10.4 Missing models](/papers/helm/10-4-missing-models.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)

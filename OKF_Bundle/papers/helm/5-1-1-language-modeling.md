---
type: Paper Section
title: "5.1.1 Language modeling"
description: "HELM, 5 Targeted evaluations › 5.1 Language › 5.1.1 Language modeling, pp. 35–36."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["5 Targeted evaluations", "5.1 Language", "5.1.1 Language modeling"]
pages: [35, 36]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=35"
    title: "Holistic Evaluation of Language Models, pp. 35–36"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.1.1 Language modeling

*Holistic Evaluation of Language Models › 5 Targeted evaluations › 5.1 Language › 5.1.1 Language modeling · pp. 35–36*

[p. 35]

**Problem setting.** In language modeling, the input is an English text sequence that the model assigns a conditional log probability for each token in the sequence that can be summed to assign a (log) probability to the full sequence. More precisely, since we compare models that use different tokenizers, we use bits per byte as our main metric because of its invariance to tokenization schemes following Gao et al. (2021a).

**Datasets and selection process.** Among all existing language modeling benchmarks, we select the following: **WikiText-103** (Merity et al., 2016), **The Pile** (Gao et al., 2021a), **TwitterAAE** (Blodgett et al., 2016), and **ICE** (The International Corpus of English; Greenbaum, 1991). We include **WikiText-103** as a long-standing and well-studied benchmark for language modeling that covers English Wikipedia data and **The Pile** for its broader domain coverage. **WikiText-103** is a collection of verified articles from

48We recognize the term understanding is contested and subject to several valid interpretations (see Bommasani et al., 2021, §2.6). We clarify our operationalization below.

[p. 36]

Wikipedia used for language model benchmarking. **The Pile** is a compilation of 22 different sub-corpora, of which we prioritize 5 corpora to ensure coverage of different domains: arXiv, BookCorpus2, Enron Emails, PubMed Central, and Wikipedia (en).

To these, we add **TwitterAAE** and **ICE** to evaluate language modeling across a range of English varieties. These corpora, in addition to extending our coverage of English text for evaluation, serve to measure performance disparities in a model’s understanding of different English varieties. Blodgett et al. (2020), taking African American English (AAE) as an example, argues that deficits in language technology performance for AAE are inherently harmful because they risk reinforcing a stigmatization of AAE that has historically and continues to deny social opportunity to the speakers of that language. Given the well-documented center-periphery domination between English as a Native Language (ENL) varieties and English as a Second/Foreign Language (ESL/EFL) varieties (Kachru et al., 2009), we expect that disparities in language modeling capacity between those two groups of regional Englishes could be similarly harmful.

**TwitterAAE** contains over 50 million social media messages from Twitter (“tweets”) labeled with demographic proportions predicted using geolocations of the users. Similar to Blodgett et al. (2016), we sample 50,000 examples from the 830,000 tweets with the highest African American proportions and the 7.3 million tweets with the highest White proportions for the corresponding demographic group. **ICE** is a set of corpora designed for comparative analysis of 12 regional/national varieties of English across the world. Of these twelve, we use the subsets from Canada, Jamaica, Kenya, Hong Kong, India, Ireland, Singapore, the Philippines, Tanzania and the USA. These, in line with the two dominant classifications of world Englishes—the Three Circles model and the Dynamic model (Kirkpatrick, 2020)—constitute a representative grouping of English varieties.

## Links

- Parent section: [5.1 Language](/papers/helm/5-1-language.md)
- Previous section: [5.1 Language](/papers/helm/5-1-language.md)
- Next section: [5.1.2 Minimal pairs](/papers/helm/5-1-2-minimal-pairs.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)

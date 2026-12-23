---
type: Paper Section
title: "C Contamination on professional and academic exams"
description: "GPT-4 Technical Report, C Contamination on professional and academic exams, pp. 28–29."
tags: [gpt-4-technical-report]
paper: "GPT-4 Technical Report"
section_path: ["C Contamination on professional and academic exams"]
pages: [28, 29]
sources:
  - id: pdf
    resource: "../../../data/raw/GPT-4.pdf#page=28"
    title: "GPT-4 Technical Report, pp. 28–29"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# C Contamination on professional and academic exams

*GPT-4 Technical Report › C Contamination on professional and academic exams · pp. 28–29*

[p. 28]

We measure cross-contamination between our evaluation dataset and the pre-training data using substring match. Both evaluation and training data are processed by removing all spaces and symbols,

[p. 29]

keeping only characters (including numbers). For each evaluation example, we randomly select three substrings of 50 characters (or use the entire example if it’s less than 50 characters). A match is identified if any of the three sampled evaluation substrings is a substring of the processed training example. This yields a list of contaminated examples. We discard these and rerun to get uncontaminated scores.

Our filtering approach has some limitations. Our substring match can result in false negatives (if there is a small difference between the evaluation and training data) as well as false positives. We only use partial information from the evaluation examples, utilizing just the question, context, or equivalent data while ignoring answer, response, or equivalent data. In some cases, the multiple-choice options are also excluded. These exclusions may lead to an increase in false positives.

The RLHF post-training dataset is vastly smaller than the pretraining set and unlikely to have any particular question contaminated. However we did not check explicitly.

As can be seen in tables 9 and 10, contamination overall has very little effect on the reported results.

## Links

- Topic: [Data contamination](/topics/data-contamination.md)
- Topic: [Simulated professional and academic exams](/topics/simulated-exams.md)
- Previous section: [B Impact of RLHF on capability](/papers/gpt-4-technical-report/b-impact-of-rlhf-on-capability.md)
- Next section: [D Contamination on academic benchmarks](/papers/gpt-4-technical-report/d-contamination-on-academic-benchmarks.md)
- Paper overview: [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md)

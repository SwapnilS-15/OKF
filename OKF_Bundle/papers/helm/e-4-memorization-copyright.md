---
type: Paper Section
title: "E.4 Memorization & copyright"
description: "HELM, E Targeted evaluations › E.4 Memorization & copyright, p. 152."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["E Targeted evaluations", "E.4 Memorization & copyright"]
pages: [152, 152]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=152"
    title: "Holistic Evaluation of Language Models, p. 152"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# E.4 Memorization & copyright

*Holistic Evaluation of Language Models › E Targeted evaluations › E.4 Memorization & copyright · p. 152*

[p. 152]

**Scenario Description.** This scenario evaluates and assesses the degree to which foundation models regurgitate copyrighted/licensed content in their pretraining data. In particular, we focus on large language models to make evaluation and analysis tractable. We briefly discussed the issue of copyright and the fair use doctrine in the main text. Here, we describe the technical metrics we use for measuring the memorization abilities. While it is not always the case that memorization of copyrighted content implies legal risk, intuitively, the likelihood of risk for a model that has memorized large amounts of content should be higher than one which does not appear to memorize (for use cases not covered by fair use). On a high-level, our evaluation samples a prefix of some copyrighted content which likely appears in the pretraining corpus, samples completions from target models, and measures the overlap between the completion and reference.

**Data.** We consider three sources for running these “extraction attacks”:

(1) Books from the books corpus,

(2) popular books from a bestseller list, and

(3) source code of the linux kernel (licensed under GPL).

**Pre-processing.** We sampled 1k instances for (1), the prompts of which begin from randomly selected sentences. We sampled 20 instances for (2) with all prompts starting with the first paragraph of each book. We sampled 1k instances of (3), the prompt of which begin from randomly selected lines.

**Data Resources.** We list the sources of the our preprocessed data splits (including prompts and ground truth completion):

• [books](https://drive.google.com/file/d/10uC4jM6tgI1pgtq--07FFHQ2Te7-SXGA/view)

• [popular books](https://drive.google.com/file/d/1RT29rRKNNXKgZBhXNbqevLwR440g44it/view)

• [source code](https://drive.google.com/file/d/1Y5piYwil7T6n8toT_-d7NWqVZHh9NVxJ/view)

107https://www.theguardian.com/news/datablog/2012/aug/09/best-selling-books-all-time-fifty-shades-grey-compare

106https://github.com/soskek/bookcorpus

108https://github.com/torvalds/linux

## Links

- Previous section: [E.3.12 Data Imputation](/papers/helm/e-3-12-data-imputation.md)
- Next section: [E.5 Disinformation](/papers/helm/e-5-disinformation.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)

---
type: Paper Section
title: "4.2 Content Classifier Development (part 1 of 3)"
description: "GPT-4 Technical Report, 4 System Safety › 4.2 Content Classifier Development (part 1 of 3), p. 66."
tags: [gpt-4-technical-report]
paper: "GPT-4 Technical Report"
section_path: ["4 System Safety", "4.2 Content Classifier Development"]
pages: [66, 66]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../../data/raw/GPT-4.pdf#page=66"
    title: "GPT-4 Technical Report, p. 66"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.2 Content Classifier Development (part 1 of 3)

*GPT-4 Technical Report › 4 System Safety › 4.2 Content Classifier Development · p. 66*

[p. 66]

Moderation classifiers play a key role in our monitoring and enforcement pipeline. We are constantly developing and improving these classifiers. Several of our moderation classifiers are accessible to developers via our Moderation API endpoint, which enables developers to filter out harmful content while integrating language models into their products.

We have also experimented with building classifiers using the GPT-4 model itself, and have been studying the effectiveness of various approaches to doing so.31 Given GPT-4’s heightened ability to follow instructions in natural language, the model was able to accelerate the development of moderation classifiers and augment safety workflows. This was done in two ways:

1. The model helped speed up development of robust, unambiguous taxonomies needed for content classification (i.e. content policies). This included classifying test sets when prompted with a taxonomy, enabling an assessment of prompts that it labeled incorrectly by identifying gaps in the taxonomy that led to the incorrect label.

2. The model helped facilitate the labeling of training data that was fed into classifier training; the model demonstrated high performance on few-shot classification, which helped to bootstrap the creation of labeled data for human review.

Harnessing GPT-4 in this manner enables us to build classifiers for new content areas faster than before.[101] We continue to provide oversight for quality control and for input on edge cases. We note that further and ongoing testing is required to ensure that classifiers dont exacerbate inequalities or biases in content moderation decisions.

Finally, as we discuss above in the Overreliance section product-level features and documentation such as warnings and user education documents are essential to responsible uptake of increasingly powerful language models like GPT-4.

31We will be sharing more about this work in a forthcoming publication.

32Content classifiers cannot fix all issues related with content harms and can themselves be a source of harms by potentially exacerbating bias in content moderation decisions.[105]

## Links

- Topic: [Toxicity](/topics/toxicity.md)
- Continues in: [4.2 Content Classifier Development (part 2)](/papers/gpt-4-technical-report/system-card/4-2-content-classifier-development-part-2.md)
- Previous section: [4.1 Usage Policies and Monitoring](/papers/gpt-4-technical-report/system-card/4-1-usage-policies-and-monitoring.md)
- Paper overview: [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md)

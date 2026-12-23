---
type: Paper Section
title: "4.1 Visual Inputs"
description: "GPT-4 Technical Report, 4 Capabilities › 4.1 Visual Inputs, pp. 8–9."
tags: [gpt-4-technical-report]
paper: "GPT-4 Technical Report"
section_path: ["4 Capabilities", "4.1 Visual Inputs"]
pages: [8, 9]
sources:
  - id: pdf
    resource: "../../../data/raw/GPT-4.pdf#page=8"
    title: "GPT-4 Technical Report, pp. 8–9"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.1 Visual Inputs

*GPT-4 Technical Report › 4 Capabilities › 4.1 Visual Inputs · pp. 8–9*

[p. 8]

GPT-4 accepts prompts consisting of both images and text, which – parallel to the text-only setting – lets the user specify any vision or language task. Specifically, the model generates text outputs given inputs consisting of arbitrarily interlaced text and images. Over a range of domains – including documents with text and photographs, diagrams, or screenshots – GPT-4 exhibits similar capabilities as it does on text-only inputs. An example of GPT-4’s visual input can be found in Table 3. The standard test-time techniques developed for language models (e.g. few-shot prompting, chain-of-thought, etc) are similarly effective when using both images and text - see Appendix G for examples.

Preliminary results on a narrow set of academic vision benchmarks can be found in the GPT-4 blog post [65]. We plan to release more information about GPT-4’s visual capabilities in follow-up work.

[p. 9]

Example of GPT-4 visual input:

User

What is funny about this image? Describe it panel by panel.

Source: [https://www.reddit.com/r/hmmm/comments/ubab5v/hmmm/](https://www.reddit.com/r/hmmm/comments/ubab5v/hmmm/)

GPT-4 The image shows a package for a "Lightning Cable" adapter with three panels.

Panel 1: A smartphone with a VGA connector (a large, blue, 15-pin connector typically used for computer monitors) plugged into its charging port.

Panel 2: The package for the "Lightning Cable" adapter with a picture of a VGA connector on it.

Panel 3: A close-up of the VGA connector with a small Lightning connector (used for charging iPhones and other Apple devices) at the end.

The humor in this image comes from the absurdity of plugging a large, outdated VGA connector into a small, modern smartphone charging port.

**Table 3.** Example prompt demonstrating GPT-4’s visual input capability. The prompt consists of a question about an image with multiple panels which GPT-4 is able to answer.

## Links

- Topic: [Chain-of-thought (CoT) prompting](/topics/chain-of-thought-prompting.md)
- Topic: [GPT-4](/topics/gpt-4.md)
- Topic: [Multimodality](/topics/multimodality.md)
- Parent section: [4 Capabilities](/papers/gpt-4-technical-report/4-capabilities-part-1.md)
- Previous section: [4 Capabilities](/papers/gpt-4-technical-report/4-capabilities-part-3.md)
- Next section: [5 Limitations](/papers/gpt-4-technical-report/5-limitations.md)
- Paper overview: [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md)

---
type: Paper Section
title: "A.4 Images"
description: "GPT-4 Technical Report, A Exam Benchmark Methodology › A.4 Images, p. 25."
tags: [gpt-4-technical-report]
paper: "GPT-4 Technical Report"
section_path: ["A Exam Benchmark Methodology", "A.4 Images"]
pages: [25, 25]
sources:
  - id: pdf
    resource: "../../../data/raw/GPT-4.pdf#page=25"
    title: "GPT-4 Technical Report, p. 25"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# A.4 Images

*GPT-4 Technical Report › A Exam Benchmark Methodology › A.4 Images · p. 25*

[p. 25]

Oftentimes, an exam question may include an image. Models like GPT-3.5, which consume text (but not images) as input might not have access to all the information needed to correctly solve a problem. When evaluating text models on multiple-choice questions, we included a text tag stating IMAGE: with a non-meaningful filename wherever an image would be missing. This allows us to lower-bound the text-based models’ performance on multiple-choice exams. When evaluating multimodal models on multiple-choice questions, we embedded the images into the prompt. The SAT Reading and Writing, MKSAP, Sommelier, AP Psychology, AP English Language, and AP English Literature exams’ multiple-choice sections did not contain any images. For all free-response questions, plus the USABO 2020 Semifinal, we instead transcribed any images and diagrams as objectively as possible. This reduced the manual grading load required to evaluate free-response answers, because after this transcription process the free-response prompts include no images, so the scores for GPT-4 could be run once and used for both the vision and no-vision conditions.

## Links

- Previous section: [A.3 Prompting: free-response](/papers/gpt-4-technical-report/a-3-prompting-free-response.md)
- Next section: [A.5 Scoring](/papers/gpt-4-technical-report/a-5-scoring.md)
- Paper overview: [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md)

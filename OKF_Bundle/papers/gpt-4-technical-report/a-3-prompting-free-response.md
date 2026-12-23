---
type: Paper Section
title: "A.3 Prompting: free-response"
description: "GPT-4 Technical Report, A Exam Benchmark Methodology › A.3 Prompting: free-response, p. 24."
tags: [gpt-4-technical-report]
paper: "GPT-4 Technical Report"
section_path: ["A Exam Benchmark Methodology", "A.3 Prompting: free-response"]
pages: [24, 24]
sources:
  - id: pdf
    resource: "../../../data/raw/GPT-4.pdf#page=24"
    title: "GPT-4 Technical Report, p. 24"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# A.3 Prompting: free-response

*GPT-4 Technical Report › A Exam Benchmark Methodology › A.3 Prompting: free-response · p. 24*

[p. 24]

For each free-response section, we gave the model the free-response question’s prompt as a simple instruction-following-style request, and we sampled a response using temperature 0.6. For AP exams, we used the most recent 2022 prompts, which are all publicly-available; for the SAT, we used three prompts – Sample Essay Prompt 1 and Sample Essay Prompt 2 from Test Specifications for the Redesigned SAT (CollegeBoard, 2015) plus the official SAT Practice Essay #1 (CollegeBoard, 2016) and took the average score; for the GRE, we used the issue essay and argument essay prompts from a commercially-available prep book.

Due to the longer iteration time of human expert grading, we did no methodology iteration on temperature or prompt, instead we simply ran these free response questions each only a single time at our best-guess temperature (0.6) and prompt (a simple instruction-following prompt displayed in section A.8).

All free-response questions consisting of formal essays which required evaluation of writing quality (AP English Language and Composition, AP English Literature and Composition, AP World History, AP US History, AP US Government and Politics, AP Art History, the GRE, and the SAT) were graded by 1-2 qualified third-party contractors with relevant work experience grading those essays. We sampled these responses using a few-shot prompt containing one high-quality sample GRE essay response (which you can also see in section A.8) in order to encourage the model to produce appropriately sophisticated text, rather than an unnaturally terse reply. We graded all other freeresponse questions on their technical content, according to the guidelines from the publicly-available official rubrics.

## Links

- Topic: [Simulated professional and academic exams](/topics/simulated-exams.md)
- Previous section: [A.2 Prompting: multiple-choice](/papers/gpt-4-technical-report/a-2-prompting-multiple-choice.md)
- Next section: [A.4 Images](/papers/gpt-4-technical-report/a-4-images.md)
- Paper overview: [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md)

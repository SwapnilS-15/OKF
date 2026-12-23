---
type: Paper
title: GPT-4 Technical Report
description: OpenAI's 2023 report on GPT-4, a large multimodal Transformer model; covers predictable scaling, exam and benchmark results, limitations, and an attached System Card on safety risks and mitigations.
tags: [paper, gpt-4, openai, evaluation, safety]
aliases: [GPT-4 report, OpenAI (2023), GPT-4 paper]
authors: OpenAI
year: 2023
pages_total: 100
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/gpt-4-technical-report/abstract.md"
    title: "GPT-4 Technical Report: Abstract (p. 1)"
  - id: s2
    resource: "/papers/gpt-4-technical-report/2-scope-and-limitations-of-this-technical-report.md"
    title: "GPT-4 Technical Report: 2 Scope and Limitations of this Technical Report (p. 2)"
  - id: s3
    resource: "/papers/gpt-4-technical-report/3-predictable-scaling.md"
    title: "GPT-4 Technical Report: 3 Predictable Scaling (p. 2)"
  - id: s4
    resource: "/papers/gpt-4-technical-report/4-capabilities-part-1.md"
    title: "GPT-4 Technical Report: 4 Capabilities (part 1 of 3) (pp. 4–6)"
  - id: s5
    resource: "/papers/gpt-4-technical-report/1-introduction.md"
    title: "GPT-4 Technical Report: 1 Introduction (pp. 1–2)"
  - id: s6
    resource: "/papers/gpt-4-technical-report/4-capabilities-part-3.md"
    title: "GPT-4 Technical Report: 4 Capabilities (part 3 of 3) (pp. 7–8)"
  - id: s7
    resource: "/papers/gpt-4-technical-report/4-1-visual-inputs.md"
    title: "GPT-4 Technical Report: 4.1 Visual Inputs (pp. 8–9)"
  - id: s8
    resource: "/papers/gpt-4-technical-report/5-limitations.md"
    title: "GPT-4 Technical Report: 5 Limitations (pp. 10–11)"
  - id: s9
    resource: "/papers/gpt-4-technical-report/6-risks-mitigations-part-1.md"
    title: "GPT-4 Technical Report: 6 Risks & mitigations (part 1 of 2) (pp. 11–13)"
  - id: s10
    resource: "/papers/gpt-4-technical-report/system-card/1-1-overview-of-findings-and-mitigations-part-1.md"
    title: "GPT-4 Technical Report: 1.1 Overview of findings and mitigations (part 1 of 2) (pp. 42–43)"
---

# GPT-4 Technical Report

**Authors:** OpenAI (cited as "OpenAI (2023)") · **Pages:** 100 · **Source PDF:** `data/raw/GPT-4.pdf`

## What it is

The report introduces [GPT-4](/topics/gpt-4.md), a large multimodal model that accepts image and text inputs and produces text outputs ([Abstract](/papers/gpt-4-technical-report/abstract.md), p. 1). GPT-4 is a Transformer-style model pre-trained to predict the next token, then fine-tuned with [RLHF](/topics/rlhf.md). The report deliberately gives **no** details on architecture, model size, hardware, training compute or dataset construction, citing the competitive landscape and safety ([2 Scope and Limitations](/papers/gpt-4-technical-report/2-scope-and-limitations-of-this-technical-report.md), p. 2).

## Key findings

- **Predictable scaling.** The team built infrastructure that behaves predictably across scales, and predicted GPT-4's final loss and HumanEval pass rate from models trained with up to 1,000–10,000× less compute. See [predictable scaling](/topics/predictable-scaling.md) and [3 Predictable Scaling](/papers/gpt-4-technical-report/3-predictable-scaling.md) (pp. 2–4).
- **Human exams.** On a simulated Uniform Bar Exam GPT-4 scored around the top 10% of test takers, while GPT-3.5 scored around the bottom 10%. The exam ability appears to come mainly from pre-training, not RLHF. See [simulated exams](/topics/simulated-exams.md) and [4 Capabilities](/papers/gpt-4-technical-report/4-capabilities-part-1.md) (pp. 4–6).
- **Benchmarks.** GPT-4 outperforms earlier language models on traditional benchmarks such as [MMLU](/topics/mmlu.md), and on translated MMLU beats the English-language state of the art in 24 of 26 languages ([1 Introduction](/papers/gpt-4-technical-report/1-introduction.md), p. 1).
- **Following intent.** On 5,214 prompts from ChatGPT and the OpenAI API, GPT-4's responses were preferred over GPT-3.5's on 70.2% of prompts ([4 Capabilities, part 3](/papers/gpt-4-technical-report/4-capabilities-part-3.md), p. 7).
- **Visual inputs.** GPT-4 accepts interleaved images and text. Few-shot and chain-of-thought prompting work with images too ([4.1 Visual Inputs](/papers/gpt-4-technical-report/4-1-visual-inputs.md), p. 8).
- **Limitations.** It still [hallucinates](/topics/hallucination.md), has a limited context window, does not learn from experience, and its knowledge mostly stops at September 2021. Post-training reduced [calibration](/topics/calibration.md) ([5 Limitations](/papers/gpt-4-technical-report/5-limitations.md), pp. 10–11).
- **Safety.** More than 50 domain experts did [red teaming](/topics/red-teaming.md). A model-assisted safety pipeline with [rule-based reward models](/topics/rule-based-reward-models.md) cut responses to disallowed requests by 82% compared with GPT-3.5 ([6 Risks & mitigations](/papers/gpt-4-technical-report/6-risks-mitigations-part-1.md), pp. 11–13).

## Structure

- Main report: sections 1–7 (pp. 1–18) and appendices A–G (exam methodology, RLHF impact, contamination, GSM-8K, multilingual MMLU, visual examples).
- **System Card** (from p. 41): GPT-4's observed safety challenges (hallucinations, harmful content, disinformation, weapons proliferation, privacy, cybersecurity, risky emergent behaviours, economic impacts, overreliance) and the mitigations. Start at the [System Card overview](/papers/gpt-4-technical-report/system-card/1-1-overview-of-findings-and-mitigations-part-1.md).

## Related

- Other papers that study GPT-4: [Sparks of AGI](/papers/sparks-of-agi/overview.md) (early experiments with GPT-4) and [A Survey of Large Language Models](/papers/llm-survey/overview.md).
- Topics: [GPT-4](/topics/gpt-4.md), [predictable scaling](/topics/predictable-scaling.md), [data contamination](/topics/data-contamination.md), [red teaming](/topics/red-teaming.md), [overreliance](/topics/overreliance.md), [hallucination](/topics/hallucination.md).

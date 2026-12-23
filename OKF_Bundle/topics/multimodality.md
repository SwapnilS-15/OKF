---
type: Concept
title: Multimodality
description: Models that take in or produce more than one modality (text, images, audio); covers GPT-4's image input, multimodal LLMs (image encoder + connector + LLM) and multimodal foundation models.
tags: [concept, multimodal, vision, llm]
aliases: [multimodal, multimodal LLM, MLLM, vision-language model, visual inputs, image input, CLIP]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/foundation-models/4-1-3-multimodality.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.1.3 Multimodality. (pp. 77–78)"
  - id: s2
    resource: "/papers/gpt-4-technical-report/4-1-visual-inputs.md"
    title: "GPT-4 Technical Report: 4.1 Visual Inputs (pp. 8–9)"
  - id: s3
    resource: "/papers/gpt-4-technical-report/g-examples-of-gpt-4-visual-input-part-1.md"
    title: "GPT-4 Technical Report: G Examples of GPT-4 Visual Input (part 1 of 5) (p. 30)"
  - id: s4
    resource: "/papers/gpt-4-technical-report/system-card/1-1-overview-of-findings-and-mitigations-part-1.md"
    title: "GPT-4 Technical Report: 1.1 Overview of findings and mitigations (part 1 of 2) (pp. 42–43)"
  - id: s5
    resource: "/papers/llm-survey/8-1-4-multimodal-large-language-model-part-1.md"
    title: "A Survey of Large Language Models: 8.1.4 Multimodal Large Language Model (part 1 of 3) (pp. 73–74)"
  - id: s6
    resource: "/papers/foundation-models/1-1-emergence-and-homogenization-part-2.md"
    title: "On the Opportunities and Risks of Foundation Models: 1.1 Emergence and homogenization (part 2 of 3) (pp. 4–5)"
  - id: s7
    resource: "/papers/foundation-models/2-2-vision-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 2.2 Vision (part 1 of 2) (pp. 28–29)"
  - id: s8
    resource: "/papers/foundation-models/4-8-1-advantages.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.8.1 Advantages. (pp. 109–110)"
  - id: s9
    resource: "/papers/sparks-of-agi/2-multimodal-and-interdisciplinary-composition.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 2 Multimodal and interdisciplinary composition (p. 13)"
  - id: s10
    resource: "/papers/sparks-of-agi/2-2-1-image-generation-beyond-memorization.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 2.2.1 Image generation beyond memorization (pp. 16–17)"
  - id: s11
    resource: "/papers/sparks-of-agi/2-3-music.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 2.3 Music (pp. 19–20)"
---

# Multimodality

## Summary

The [Foundation Models report](/papers/foundation-models/overview.md) calls multimodality "a key component of intelligence", and one of five key properties of foundation models ([4.1.3 Multimodality](/papers/foundation-models/4-1-3-multimodality.md), p. 77). [GPT-4](/topics/gpt-4.md) accepts images and text as input. The [LLM survey](/papers/llm-survey/overview.md) explains how **multimodal LLMs (MLLMs)** connect a vision encoder to an LLM.

## What the papers say

### GPT-4 Technical Report
- GPT-4 takes prompts with "arbitrarily interlaced text and images" and produces text. On documents with photos, diagrams or screenshots it "exhibits similar capabilities as it does on text-only inputs". Few-shot and chain-of-thought prompting also work with images ([4.1 Visual Inputs](/papers/gpt-4-technical-report/4-1-visual-inputs.md), p. 8). There are many examples in [Appendix G](/papers/gpt-4-technical-report/g-examples-of-gpt-4-visual-input-part-1.md) (p. 30).
- Image capabilities were out of scope for the System Card ([1.1](/papers/gpt-4-technical-report/system-card/1-1-overview-of-findings-and-mitigations-part-1.md), p. 42).

### A Survey of Large Language Models
- An MLLM "comprises an image encoder for image encoding and a LLM for text generation, associated by a connection module that aligns vision and language representations". Images are split into patches, encoded, and passed into the LLM ([8.1.4 Multimodal Large Language Model](/papers/llm-survey/8-1-4-multimodal-large-language-model-part-1.md), p. 73).

### Foundation Models report
- Vision, robotics and NLP used to develop separately, and deep learning built bridges between them. "Language learning is more effective when occurring in a grounded environment" ([4.1.3](/papers/foundation-models/4-1-3-multimodality.md), p. 77).
- Multimodal foundation models can bring together all the data in a domain, e.g. medical images, structured data and clinical text in healthcare ([1.1, part 2](/papers/foundation-models/1-1-emergence-and-homogenization-part-2.md), p. 5). The vision capability is discussed in [2.2 Vision](/papers/foundation-models/2-2-vision-part-1.md) (p. 28).
- CLIP, trained on images plus natural-language text, is more robust to some ImageNet distribution shifts ([4.8.1](/papers/foundation-models/4-8-1-advantages.md), p. 109).

### Sparks of AGI
- The early GPT-4 they tested was **text-only**. Even so, they explored vision (drawing images with code, e.g. TikZ or SVG) and audio (music in ABC notation) ([2 Multimodal and interdisciplinary composition](/papers/sparks-of-agi/2-multimodal-and-interdisciplinary-composition.md), p. 13; [2.2 Vision](/papers/sparks-of-agi/2-2-1-image-generation-beyond-memorization.md), [2.3 Music](/papers/sparks-of-agi/2-3-music.md)).

## Related topics
- [GPT-4](/topics/gpt-4.md)
- [Foundation model](/topics/foundation-model.md)
- [Robustness](/topics/robustness.md)

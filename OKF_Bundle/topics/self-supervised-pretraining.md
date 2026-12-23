---
type: Method
title: Self-supervised pre-training
description: Training a model on huge unlabeled data with a task derived from the data itself (next-token prediction, masked language modeling), the first and most expensive stage of building an LLM or foundation model.
tags: [method, pre-training, training, data]
aliases: [pre-training, pretraining, self-supervised learning, SSL, next-token prediction, masked language modeling, MLM, pre-training data, training corpus, Common Crawl]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/foundation-models/1-1-emergence-and-homogenization-part-2.md"
    title: "On the Opportunities and Risks of Foundation Models: 1.1 Emergence and homogenization (part 2 of 3) (pp. 4–5)"
  - id: s2
    resource: "/papers/foundation-models/4-2-1-goals-of-training-objectives.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.2.1 Goals of training objectives. (pp. 81–82)"
  - id: s3
    resource: "/papers/foundation-models/4-2-2-design-trade-offs-in-current-ssl-methods-part-1.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.2.2 Design trade-offs in current SSL methods. (part 1 of 2) (pp. 82–83)"
  - id: s4
    resource: "/papers/foundation-models/4-2-3-paths-forward.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.2.3 Paths forward. (pp. 83–84)"
  - id: s5
    resource: "/papers/foundation-models/4-6-data.md"
    title: "On the Opportunities and Risks of Foundation Models: 4.6 Data (p. 101)"
  - id: s6
    resource: "/papers/llm-survey/4-1-1-data-source-part-1.md"
    title: "A Survey of Large Language Models: 4.1.1 Data Source (part 1 of 2) (pp. 17–18)"
  - id: s7
    resource: "/papers/llm-survey/4-1-2-data-preprocessing-part-1.md"
    title: "A Survey of Large Language Models: 4.1.2 Data Preprocessing (part 1 of 3) (pp. 18–19)"
  - id: s8
    resource: "/papers/llm-survey/4-1-3-data-scheduling-part-1.md"
    title: "A Survey of Large Language Models: 4.1.3 Data Scheduling (part 1 of 2) (p. 20)"
  - id: s9
    resource: "/papers/llm-survey/4-1-4-summary-of-data-preparation.md"
    title: "A Survey of Large Language Models: 4.1.4 Summary of Data Preparation (p. 21)"
  - id: s10
    resource: "/papers/llm-survey/4-2-3-pre-training-tasks.md"
    title: "A Survey of Large Language Models: 4.2.3 Pre-training Tasks (p. 26)"
  - id: s11
    resource: "/papers/llm-survey/3-2-commonly-used-corpora-for-pre-training-part-1.md"
    title: "A Survey of Large Language Models: 3.2 Commonly Used Corpora for Pre-training (part 1 of 2) (pp. 13–14)"
  - id: s12
    resource: "/papers/llm-survey/4-3-1-optimization-setting.md"
    title: "A Survey of Large Language Models: 4.3.1 Optimization Setting (pp. 28–29)"
  - id: s13
    resource: "/papers/llm-survey/4-3-2-scalable-training-techniques-part-1.md"
    title: "A Survey of Large Language Models: 4.3.2 Scalable Training Techniques (part 1 of 2) (pp. 29–30)"
  - id: s14
    resource: "/papers/gpt-4-technical-report/2-scope-and-limitations-of-this-technical-report.md"
    title: "GPT-4 Technical Report: 2 Scope and Limitations of this Technical Report (p. 2)"
  - id: s15
    resource: "/papers/gpt-4-technical-report/4-capabilities-part-2.md"
    title: "GPT-4 Technical Report: 4 Capabilities (part 2 of 3) (pp. 6–7)"
---

# Self-supervised pre-training

## Summary

In **self-supervised learning**, "the pretraining task is derived automatically from unannotated data". BERT's masked language modelling (predict a missing word from its context) and GPT's autoregressive language modelling (predict the next word) are examples. These tasks scale with unlabeled data and are "richer and potentially more useful" than training on a limited label space ([1.1 Emergence and homogenization, part 2](/papers/foundation-models/1-1-emergence-and-homogenization-part-2.md), p. 4). Pre-training is followed by [adaptation](/topics/adaptation-and-fine-tuning.md): fine-tuning, [instruction tuning](/topics/instruction-tuning.md), [RLHF](/topics/rlhf.md) or prompting.

## What the papers say

### Foundation Models report
- **History:** word embeddings came first, then autoregressive language modelling (GPT, ELMo, ULMFiT), then the Transformer wave (BERT, GPT-2, RoBERTa, T5, BART). After BERT, self-supervised LMs became "a substrate of NLP" ([1.1, part 2](/papers/foundation-models/1-1-emergence-and-homogenization-part-2.md), pp. 4–5).
- **Training goals and trade-offs** for self-supervised methods are in [4.2.1 Goals of training objectives](/papers/foundation-models/4-2-1-goals-of-training-objectives.md), [4.2.2 Design trade-offs](/papers/foundation-models/4-2-2-design-trade-offs-in-current-ssl-methods-part-1.md) and [4.2.3 Paths forward](/papers/foundation-models/4-2-3-paths-forward.md) (pp. 81–84). Data management is in [4.6 Data](/papers/foundation-models/4-6-data.md) (p. 101).

### A Survey of Large Language Models
- **Data sources:** *general* data (webpages such as CommonCrawl, which must be filtered for quality; books such as Books3 and BookCorpus2 for long-range dependencies; conversation text such as Reddit) and *specialized* data (multilingual text, e.g. BLOOM's 46 and PaLM's 122 languages; scientific text; code) ([4.1.1 Data Source](/papers/llm-survey/4-1-1-data-source-part-1.md), p. 17).
- **Preprocessing:** quality filtering, de-duplication at sentence, document and dataset level (duplicates reduce diversity and destabilize training), privacy reduction and tokenization ([4.1.2 Data Preprocessing](/papers/llm-survey/4-1-2-data-preprocessing-part-1.md), p. 18). Data mixtures and curricula are in [4.1.3 Data Scheduling](/papers/llm-survey/4-1-3-data-scheduling-part-1.md) (p. 20). A summary is in [4.1.4](/papers/llm-survey/4-1-4-summary-of-data-preparation.md) (p. 21).
- **Objectives:** language modelling for decoder-only LLMs such as GPT-3 and PaLM, denoising autoencoding, Mixture-of-Denoisers ([4.2.3](/papers/llm-survey/4-2-3-pre-training-tasks.md), p. 26).
- **Corpora:** commonly used corpora such as CommonCrawl-derived sets, RefinedWeb (~5T tokens; 600B open), books and Wikipedia ([3.2 Commonly Used Corpora](/papers/llm-survey/3-2-commonly-used-corpora-for-pre-training-part-1.md), p. 13).
- **Training at scale:** optimization settings and scalable techniques such as 3D parallelism, ZeRO and mixed precision ([4.3.1](/papers/llm-survey/4-3-1-optimization-setting.md), [4.3.2](/papers/llm-survey/4-3-2-scalable-training-techniques-part-1.md), pp. 28–29).

### GPT-4 Technical Report
- GPT-4 was pre-trained on "publicly available data (such as internet data) and data licensed from third-party providers". No further dataset details are given ([2 Scope and Limitations](/papers/gpt-4-technical-report/2-scope-and-limitations-of-this-technical-report.md), p. 2). Its exam abilities seem to come mainly from pre-training ([4 Capabilities, part 2](/papers/gpt-4-technical-report/4-capabilities-part-2.md), p. 6).

## Related topics
- [Transformer](/topics/transformer.md) · [Scaling laws](/topics/scaling-laws.md)
- [Foundation model](/topics/foundation-model.md)
- [Data contamination](/topics/data-contamination.md)
- [Hallucination](/topics/hallucination.md) (bad pre-training data is one source)

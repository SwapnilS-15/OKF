---
type: Paper
title: A Survey of Large Language Models
description: A large, continuously updated survey (Renmin University of China) of LLMs, covering background, resources, pre-training, post-training (instruction and alignment tuning), utilization (prompting, ICL, CoT, planning), evaluation and advanced topics.
tags: [paper, survey, llm, pre-training, alignment, evaluation]
aliases: [LLM survey, LLM Survey, Zhao et al., A Survey of LLMs, RUCAIBox survey]
authors: Wayne Xin Zhao, Kun Zhou, Junyi Li, Tianyi Tang, Xiaolei Wang, Yupeng Hou, Yingqian Min, Beichen Zhang, Junjie Zhang, Zican Dong, et al. (Gaoling School of AI, Renmin University of China)
year: "2023 (this version: v18/v19, March 2026)"
pages_total: 144
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/llm-survey/abstract.md"
    title: "A Survey of Large Language Models: Abstract (p. 1)"
  - id: s2
    resource: "/papers/llm-survey/1-introduction-part-1.md"
    title: "A Survey of Large Language Models: 1 INTRODUCTION (part 1 of 4) (pp. 1–2)"
  - id: s3
    resource: "/papers/llm-survey/2-1-background-for-llms-part-1.md"
    title: "A Survey of Large Language Models: 2.1 Background for LLMs (part 1 of 5) (pp. 4–5)"
  - id: s4
    resource: "/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-1.md"
    title: "A Survey of Large Language Models: 2.2 Technical Evolution of GPT-series Models (part 1 of 6) (p. 7)"
  - id: s5
    resource: "/papers/llm-survey/3-1-publicly-available-model-checkpoints-or-apis-part-1.md"
    title: "A Survey of Large Language Models: 3.1 Publicly Available Model Checkpoints or APIs (part 1 of 3) (p. 11)"
  - id: s6
    resource: "/papers/llm-survey/3-2-commonly-used-corpora-for-pre-training-part-1.md"
    title: "A Survey of Large Language Models: 3.2 Commonly Used Corpora for Pre-training (part 1 of 2) (pp. 13–14)"
  - id: s7
    resource: "/papers/llm-survey/6-4-1-the-overall-framework.md"
    title: "A Survey of Large Language Models: 6.4.1 The Overall Framework (p. 54)"
  - id: s8
    resource: "/papers/llm-survey/7-3-1-comprehensive-evaluation-benchmarks.md"
    title: "A Survey of Large Language Models: 7.3.1 Comprehensive Evaluation Benchmarks (p. 63)"
  - id: s9
    resource: "/papers/llm-survey/10-conclusion-and-future-directions-part-1.md"
    title: "A Survey of Large Language Models: 10 CONCLUSION AND FUTURE DIRECTIONS (part 1 of 5) (pp. 96–97)"
  - id: s10
    resource: "/papers/llm-survey/2-1-background-for-llms-part-4.md"
    title: "A Survey of Large Language Models: 2.1 Background for LLMs (part 4 of 5) (pp. 6–7)"
---

# A Survey of Large Language Models

**Authors:** Wayne Xin Zhao, Kun Zhou, Junyi Li and others (mainly Gaoling School of Artificial Intelligence, Renmin University of China) · **Pages:** 144 · **Source PDF:** `data/raw/LLMs.pdf` · arXiv 2303.18223. This copy is a 2026 revision (v18 notes a major update on March 7, 2026).

## What it is

A broad review of [large language models](/topics/large-language-model.md). The survey traces language modelling through four stages: statistical, neural, pre-trained and large language models. It then organizes LLM research around **pre-training, adaptation (post-training), utilization and capacity evaluation**, and summarizes resources and open problems ([Abstract](/papers/llm-survey/abstract.md), p. 1; [1 Introduction](/papers/llm-survey/1-introduction-part-1.md), p. 1). It uses a loose definition of LLMs, mainly models above 10B parameters ([2.1 Background](/papers/llm-survey/2-1-background-for-llms-part-1.md), p. 4).

## Structure

- **§2 Overview:** [scaling laws](/topics/scaling-laws.md) (KM and Chinchilla), [emergent abilities](/topics/emergent-abilities.md) (in-context learning, instruction following, step-by-step reasoning), key techniques, and the [evolution of the GPT series](/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-1.md) (pp. 4–11).
- **§3 Resources:** [public checkpoints and APIs](/papers/llm-survey/3-1-publicly-available-model-checkpoints-or-apis-part-1.md), [pre-training corpora](/papers/llm-survey/3-2-commonly-used-corpora-for-pre-training-part-1.md), instruction and alignment datasets, libraries.
- **§4 Pre-training:** [data collection and preparation](/topics/self-supervised-pretraining.md), [architectures](/topics/transformer.md), model training.
- **§5 Post-training:** [instruction tuning](/topics/instruction-tuning.md), [alignment tuning and RLHF](/topics/rlhf.md), [parameter-efficient adaptation](/topics/parameter-efficient-fine-tuning.md).
- **§6 Utilization:** prompting, [in-context learning](/topics/in-context-learning.md), [chain-of-thought](/topics/chain-of-thought-prompting.md), [planning](/papers/llm-survey/6-4-1-the-overall-framework.md).
- **§7 Capacity and evaluation:** basic abilities (generation, knowledge, [reasoning](/topics/mathematical-reasoning.md)), advanced abilities ([alignment](/topics/alignment.md), environment interaction, [tool use](/topics/tool-use.md)), [benchmarks](/papers/llm-survey/7-3-1-comprehensive-evaluation-benchmarks.md), an empirical evaluation.
- **§8 Applications:** classic NLP, IR, recommendation, [multimodal LLMs](/topics/multimodality.md), KG-enhanced LLMs, LLM-as-evaluator, specific domains.
- **§9 Advanced topics:** long context, [agents](/topics/tool-use.md), training/inference optimization, [model compression](/topics/model-compression.md), [retrieval-augmented generation](/topics/retrieval-augmented-generation.md), [hallucination](/topics/hallucination.md), complex reasoning with long CoT.
- **§10 Conclusion and future directions** ([pp. 96–97](/papers/llm-survey/10-conclusion-and-future-directions-part-1.md)).

## Key points
- When parameter scale passes a certain level, models gain "special abilities (e.g., in-context learning) that are not present in small-scale language models (e.g., BERT)" ([Abstract](/papers/llm-survey/abstract.md), p. 1).
- After ChatGPT's release, arXiv papers mentioning "large language model" went from 0.40 to 8.58 per day ([1 Introduction](/papers/llm-survey/1-introduction-part-1.md), p. 2).
- Key techniques behind LLM success: scaling, training, ability eliciting, alignment tuning and tools manipulation ([2.1 Key techniques](/papers/llm-survey/2-1-background-for-llms-part-4.md), pp. 6–7).

## Related
- Models covered: [GPT-3](/topics/gpt-3.md), [InstructGPT](/topics/instructgpt.md), [ChatGPT](/topics/chatgpt.md), [GPT-4](/topics/gpt-4.md), [Codex](/topics/codex.md), [PaLM](/topics/palm.md), [LLaMA](/topics/llama.md), [BERT](/topics/bert.md).
- Other papers: [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md), [HELM](/papers/helm/overview.md), [Foundation Models report](/papers/foundation-models/overview.md), [Sparks of AGI](/papers/sparks-of-agi/overview.md).

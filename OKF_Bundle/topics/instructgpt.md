---
type: Model
title: InstructGPT
description: OpenAI's GPT-3 models fine-tuned with human feedback (January 2022), which set up the three-stage RLHF recipe; text-davinci-002 is the strongest model in HELM.
tags: [model, openai, rlhf, alignment, gpt]
aliases: [Instruct GPT, text-davinci-002, text-davinci-001, text-davinci-003, Ouyang et al. 2022]
organization: OpenAI
released: January 2022
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-4.md"
    title: "A Survey of Large Language Models: 2.2 Technical Evolution of GPT-series Models (part 4 of 6) (pp. 9–10)"
  - id: s2
    resource: "/papers/llm-survey/5-2-3-reinforcement-learning-from-human-feedback-part-1.md"
    title: "A Survey of Large Language Models: 5.2.3 Reinforcement Learning from Human Feedback (part 1 of 3) (p. 38)"
  - id: s3
    resource: "/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-3.md"
    title: "A Survey of Large Language Models: 2.2 Technical Evolution of GPT-series Models (part 3 of 6) (pp. 8–9)"
  - id: s4
    resource: "/papers/helm/i-models-part-2.md"
    title: "Holistic Evaluation of Language Models: I Models (part 2 of 2) (pp. 159–160)"
  - id: s5
    resource: "/papers/helm/1-2-empirical-findings-part-1.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 1 of 4) (pp. 6–7)"
  - id: s6
    resource: "/papers/helm/1-2-empirical-findings-part-3.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 3 of 4) (pp. 8–9)"
  - id: s7
    resource: "/papers/helm/1-2-empirical-findings-part-4.md"
    title: "Holistic Evaluation of Language Models: 1.2 Empirical findings (part 4 of 4) (pp. 9–10)"
  - id: s8
    resource: "/papers/gpt-4-technical-report/6-risks-mitigations-part-1.md"
    title: "GPT-4 Technical Report: 6 Risks & mitigations (part 1 of 2) (pp. 11–13)"
---

# InstructGPT

## Summary

InstructGPT (Ouyang et al., 2022) improved [GPT-3](/topics/gpt-3.md) for human alignment and "formally established a three-stage reinforcement learning from human feedback (RLHF) algorithm" ([LLM survey 2.2, part 4](/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-4.md), p. 10). The three stages are supervised fine-tuning, reward-model training and PPO. It is the direct ancestor of [ChatGPT](/topics/chatgpt.md). See [RLHF](/topics/rlhf.md).

## What the papers say

### A Survey of Large Language Models
- Starts from the 175B GPT-3, with a 6B GPT-3 as reward model trained on labelers' rankings of outputs. Labelers wrote prompts and demonstrations for open QA, brainstorming, chatting and rewriting ([5.2.3 RLHF](/papers/llm-survey/5-2-3-reinforcement-learning-from-human-feedback-part-1.md), p. 38).
- OpenAI's papers rarely say "instruction tuning". They describe it as supervised fine-tuning on human demonstrations ([2.2, part 4](/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-4.md)).
- Listed as a 175B model based on GPT-3, adapted with both instruction tuning and RLHF, released March 2022 (Table 1, [2.2, part 3](/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-3.md)).

### HELM
- HELM evaluates InstructGPT models by their API names (text-ada-001, text-babbage-001, text-curie-001, text-davinci-002), noting they "differ significantly from the models described in the original InstructGPT paper" ([I Models, part 2](/papers/helm/i-models-part-2.md), p. 159).
- **text-davinci-002 is HELM's standout model:** best on accuracy, robustness and fairness; most accurate on all 9 QA scenarios; 62.0% on TruthfulQA vs 36.2% for second place; 89.5% on BBQ; and a new state of the art on NarrativeQA (74.4% ROUGE-L) ([1.2 Empirical findings](/papers/helm/1-2-empirical-findings-part-1.md), pp. 6–9; [part 3](/papers/helm/1-2-empirical-findings-part-3.md); [part 4](/papers/helm/1-2-empirical-findings-part-4.md)). See [instruction tuning](/topics/instruction-tuning.md).
- It also shows among the highest rates of verbatim regurgitation of copyrighted text, in line with its accuracy ([1.2, part 3](/papers/helm/1-2-empirical-findings-part-3.md), p. 8).

### GPT-4 Technical Report
- GPT-4 uses RLHF "as with prior GPT models", citing the InstructGPT work ([6 Risks & mitigations](/papers/gpt-4-technical-report/6-risks-mitigations-part-1.md), p. 12).

## Related topics
- [RLHF](/topics/rlhf.md) · [Alignment](/topics/alignment.md) · [Instruction tuning](/topics/instruction-tuning.md)
- [GPT-3](/topics/gpt-3.md) · [ChatGPT](/topics/chatgpt.md)

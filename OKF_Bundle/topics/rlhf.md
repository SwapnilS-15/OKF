---
type: Method
title: Reinforcement learning from human feedback (RLHF)
description: Aligning an LLM by training a reward model on human preference rankings and then optimizing the LLM against it with RL (usually PPO), as in InstructGPT, ChatGPT and GPT-4.
tags: [method, alignment, post-training, reinforcement-learning]
aliases: [RLHF, reinforcement learning with human feedback, PPO, reward model, preference learning, human feedback]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/llm-survey/5-2-3-reinforcement-learning-from-human-feedback-part-1.md"
    title: "A Survey of Large Language Models: 5.2.3 Reinforcement Learning from Human Feedback (part 1 of 3) (p. 38)"
  - id: s2
    resource: "/papers/llm-survey/5-2-4-alignment-without-rlhf-part-1.md"
    title: "A Survey of Large Language Models: 5.2.4 Alignment without RLHF (part 1 of 3) (p. 40)"
  - id: s3
    resource: "/papers/llm-survey/5-2-4-alignment-without-rlhf-part-2.md"
    title: "A Survey of Large Language Models: 5.2.4 Alignment without RLHF (part 2 of 3) (p. 41)"
  - id: s4
    resource: "/papers/llm-survey/5-2-1-background-and-criteria-for-alignment.md"
    title: "A Survey of Large Language Models: 5.2.1 Background and Criteria for Alignment (pp. 36–37)"
  - id: s5
    resource: "/papers/llm-survey/5-2-2-collecting-human-feedback-part-1.md"
    title: "A Survey of Large Language Models: 5.2.2 Collecting Human Feedback (part 1 of 2) (pp. 37–38)"
  - id: s6
    resource: "/papers/llm-survey/5-2-5-remarks-on-sft-and-rlhf-part-1.md"
    title: "A Survey of Large Language Models: 5.2.5 Remarks on SFT and RLHF (part 1 of 2) (pp. 41–42)"
  - id: s7
    resource: "/papers/gpt-4-technical-report/2-scope-and-limitations-of-this-technical-report.md"
    title: "GPT-4 Technical Report: 2 Scope and Limitations of this Technical Report (p. 2)"
  - id: s8
    resource: "/papers/gpt-4-technical-report/b-impact-of-rlhf-on-capability.md"
    title: "GPT-4 Technical Report: B Impact of RLHF on capability (p. 28)"
  - id: s9
    resource: "/papers/gpt-4-technical-report/5-limitations.md"
    title: "GPT-4 Technical Report: 5 Limitations (pp. 10–11)"
  - id: s10
    resource: "/papers/gpt-4-technical-report/6-risks-mitigations-part-1.md"
    title: "GPT-4 Technical Report: 6 Risks & mitigations (part 1 of 2) (pp. 11–13)"
---

# Reinforcement learning from human feedback (RLHF)

## Summary

RLHF fine-tunes an LLM using human feedback to improve [alignment](/topics/alignment.md) criteria such as helpfulness, honesty and harmlessness. An RLHF system has **three parts**: a pre-trained LM to align, a **reward model** (RM) trained on human preferences, and an **RL algorithm**, usually Proximal Policy Optimization (PPO) ([5.2.3 RLHF](/papers/llm-survey/5-2-3-reinforcement-learning-from-human-feedback-part-1.md), p. 38). [InstructGPT](/topics/instructgpt.md) is the classic example. [GPT-4](/topics/gpt-4.md) was also fine-tuned with RLHF.

## What the papers say

### A Survey of Large Language Models
- **The three steps** ([5.2.3](/papers/llm-survey/5-2-3-reinforcement-learning-from-human-feedback-part-1.md), pp. 38–39):
  1. **Supervised fine-tuning** on human-written prompts and desired outputs (optional in some settings). See [instruction tuning](/topics/instruction-tuning.md).
  2. **Reward model training:** labelers rank model outputs, and the RM learns to predict the ranking. InstructGPT used a 6B GPT-3 as RM; DeepMind used a 7B Gopher.
  3. **RL fine-tuning** of the LM against the RM with PPO.
- InstructGPT started from the 175B GPT-3; DeepMind's GopherCite from the 280B Gopher (p. 38).
- **Limitations and alternatives:** RLHF trains several models at once (policy, reward, reference), uses a lot of memory, and PPO is complex and sensitive to hyper-parameters. Non-RL alternatives fine-tune directly on curated alignment data. **DPO** (Direct Preference Optimization) reparameterizes the reward using the policy, which removes the separate reward model ([5.2.4 Alignment without RLHF](/papers/llm-survey/5-2-4-alignment-without-rlhf-part-1.md), pp. 40–41; [part 2](/papers/llm-survey/5-2-4-alignment-without-rlhf-part-2.md)).
- **Alignment tax:** alignment can somewhat hurt general abilities ([5.2.1](/papers/llm-survey/5-2-1-background-and-criteria-for-alignment.md), p. 36).
- **Human feedback collection** is covered in [5.2.2](/papers/llm-survey/5-2-2-collecting-human-feedback-part-1.md) (p. 37), and RLHF vs SFT in [5.2.5](/papers/llm-survey/5-2-5-remarks-on-sft-and-rlhf-part-1.md) (p. 42).

### GPT-4 Technical Report
- GPT-4 was fine-tuned with RLHF after pre-training ([2 Scope and Limitations](/papers/gpt-4-technical-report/2-scope-and-limitations-of-this-technical-report.md), p. 2).
- **Capabilities mostly come from pre-training:** on exam multiple-choice questions the base model averaged 73.7% and the RLHF model 74.0% ([B Impact of RLHF on capability](/papers/gpt-4-technical-report/b-impact-of-rlhf-on-capability.md), p. 28).
- **Where RLHF helps:** on TruthfulQA the base GPT-4 is only slightly better than GPT-3.5, but after RLHF it improves a lot ([5 Limitations](/papers/gpt-4-technical-report/5-limitations.md), p. 10).
- **Where it hurts:** post-training lowered [calibration](/topics/calibration.md) (ECE 0.007 → 0.074) (same section, pp. 10–11).
- **Gaps fixed with extra signals:** after RLHF the model can still be brittle or over-cautious, so GPT-4 added safety prompts and [rule-based reward models](/topics/rule-based-reward-models.md) ([6 Risks & mitigations](/papers/gpt-4-technical-report/6-risks-mitigations-part-1.md), p. 12).

## Related topics
- [Instruction tuning](/topics/instruction-tuning.md) · [Alignment](/topics/alignment.md)
- [Rule-based reward models](/topics/rule-based-reward-models.md)
- [InstructGPT](/topics/instructgpt.md) · [ChatGPT](/topics/chatgpt.md)

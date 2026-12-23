---
type: Paper Section
title: "4 Capabilities (part 2 of 3)"
description: "GPT-4 Technical Report, 4 Capabilities (part 2 of 3), pp. 6–7."
tags: [gpt-4-technical-report]
paper: "GPT-4 Technical Report"
section_path: ["4 Capabilities"]
pages: [6, 7]
part: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/GPT-4.pdf#page=6"
    title: "GPT-4 Technical Report, pp. 6–7"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4 Capabilities (part 2 of 3)

*GPT-4 Technical Report › 4 Capabilities · pp. 6–7*

[p. 6]

Figure 4. GPT performance on academic and professional exams. In each case, we simulate the conditions and scoring of the real exam. Exams are ordered from low to high based on GPT-3.5 performance. GPT-4 outperforms GPT-3.5 on most exams tested. To be conservative we report the lower end of the range of percentiles, but this creates some artifacts on the AP exams which have very wide scoring bins. For example although GPT-4 attains the highest possible score on AP Biology (5/5), this is only shown in the plot as 85th percentile because 15 percent of test-takers achieve that score.

GPT-4 exhibits human-level performance on the majority of these professional and academic exams. Notably, it passes a simulated version of the Uniform Bar Examination with a score in the top 10% of test takers (Table 1, Figure 4).

The model’s capabilities on exams appear to stem primarily from the pre-training process and are not significantly affected by RLHF. On multiple choice questions, both the base GPT-4 model and the RLHF model perform equally well on average across the exams we tested (see Appendix B).

We also evaluated the pre-trained base GPT-4 model on traditional benchmarks designed for evaluating language models. For each benchmark we report, we ran contamination checks for test data appearing in the training set (see Appendix D for full details on per-benchmark contamination). We used few-shot prompting [1] for all benchmarks when evaluating GPT-4. GPT-4 considerably outperforms existing language models, as well as previously state-of-the-art (SOTA) systems which often have benchmark-specific crafting or additional training protocols (Table 2).

During our contamination check we discovered that portions of BIG-bench [48] were inadvertently mixed into the training set, and we excluded it from our reported results.

For GSM-8K, we include part of the training set in GPT-4’s pre-training mix (see Appendix E for details). We use chain-of-thought prompting [11] when evaluating.

[p. 7]

|  | GPT-4 GPT-3.5 LM SOTA SOTA Evaluated Evaluated Best external LM Best external model (incl. few-shot few-shot evaluated few-shot benchmark-specific tuning) |
| --- | --- |
| MMLU [49] Multiple-choice questions in 57 subjects (professional & academic) HellaSwag [52] Commonsense reasoning around everyday events AI2 Reasoning Challenge (ARC) [54] Grade-school multiple choice science questions. Challenge-set. WinoGrande [56] Commonsense reasoning around pronoun resolution HumanEval [43] Python coding tasks DROP [58] (F1 score) Reading comprehension & arithmetic. GSM-8K [60] Grade-school mathematics questions | 86.4% 70.0% 70.7% 75.2%5-shot 5-shot 5-shot U-PaLM [50] 5-shot Flan-PaLM [51]95.3% 85.5% 84.2% 85.610-shot 10-shot LLaMA (validation ALUM [53] set) [28]96.3% 85.2% 85.2% 86.5%25-shot 25-shot 8-shot PaLM [55] ST-MOE [18]87.5% 81.6% 85.1% 85.1%5-shot 5-shot 5-shot PaLM [3] 5-shot PaLM [3]67.0% 48.1% 26.2% 65.8%0-shot 0-shot 0-shot PaLM [3] CodeT + GPT-3.5 [57]80.9 64.1 70.8 88.43-shot 3-shot 1-shot PaLM [3] QDGAT [59]92.0%∗ 57.1% 58.8% 87.3%5-shot 5-shot 8-shot Minerva [61] Chinchilla + SFT+ORM-RL, chain-of-thought ORM reranking [62] |

Table 2. Performance of GPT-4 on academic benchmarks. We compare GPT-4 alongside the best SOTA (with benchmark-specific training) and the best SOTA for an LM evaluated few-shot. GPT-4 outperforms existing LMs on all benchmarks, and beats SOTA with benchmark-specific training on all datasets except DROP. For each task we report GPT-4’s performance along with the few-shot method used to evaluate. For GSM-8K, we included part of the training set in the GPT-4 pre-training mix (see Appendix E), and we use chain-of-thought prompting [11] when evaluating. For multiple-choice questions, we present all answers (ABCD) to the model and ask it to choose the letter of the answer, similarly to how a human would solve such a problem.

Many existing ML benchmarks are written in English. To gain an initial understanding of GPT-4’s capabilities in other languages, we translated the MMLU benchmark [35, 36] – a suite of multiplechoice problems spanning 57 subjects – into a variety of languages using Azure Translate (see Appendix F for example translations and prompts). We find that GPT-4 outperforms the Englishlanguage performance of GPT 3.5 and existing language models (Chinchilla [2] and PaLM [3]) for the majority of languages we tested, including low-resource languages such as Latvian, Welsh, and Swahili (Figure 5).

## Links

- Topic: [BIG-bench](/topics/big-bench.md)
- Topic: [Chain-of-thought (CoT) prompting](/topics/chain-of-thought-prompting.md)
- Topic: [Data contamination](/topics/data-contamination.md)
- Topic: [In-context learning (ICL)](/topics/in-context-learning.md)
- Topic: [Self-supervised pre-training](/topics/self-supervised-pretraining.md)
- Topic: [Simulated professional and academic exams](/topics/simulated-exams.md)
- Previous part: [4 Capabilities (part 1)](/papers/gpt-4-technical-report/4-capabilities-part-1.md)
- Continues in: [4 Capabilities (part 3)](/papers/gpt-4-technical-report/4-capabilities-part-3.md)
- Paper overview: [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md)

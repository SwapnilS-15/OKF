---
type: Paper Section
title: "3.1 Publicly Available Model Checkpoints or APIs (part 1 of 3)"
description: "LLM Survey, 3 RESOURCES OF LLMS › 3.1 Publicly Available Model Checkpoints or APIs (part 1 of 3), p. 11."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["3 RESOURCES OF LLMS", "3.1 Publicly Available Model Checkpoints or APIs"]
pages: [11, 11]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=11"
    title: "A Survey of Large Language Models, p. 11"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.1 Publicly Available Model Checkpoints or APIs (part 1 of 3)

*A Survey of Large Language Models › 3 RESOURCES OF LLMS › 3.1 Publicly Available Model Checkpoints or APIs · p. 11*

[p. 11]

Given the huge cost of model pre-training, well-trained model checkpoints are critical to the study and development of LLMs for the research community. Due to space limitation, we can only selectively discuss several representative LLMs. In addition, for inference, we can directly employ public APIs to perform our tasks, without running the model locally. Next, we introduce the publicly available model checkpoints and APIs.

**Publicly Available Model Checkpoints.** To assist researchers in selecting a suitable model based on the resource budget and usage needs, we focus on discussing the model’s parameter size, data and computational resources required for training, the relevant technologies employed by the model, and its performance evaluation in downstream tasks. For more details of LLMs, see Table 1.

• LLaMA. The LLaMA series of models has gained immense popularity and widespread attention due to its open-ness and effectiveness. From LLaMA [57], LLaMA-2 [99], LLaMA-3 [135] to LLaMA-3.1 [136], continuous updates have been made and the development is still ongoing. With increased parameters (the largest version has 405B), more pre-training tokens (15T tokens), and an extended context window (128K), LLaMA-3.1 has significantly enhanced its capabilities, and it also integrates additional components that work in synergy with the model, including new security and safety tools. In evaluation, LLaMa-3.1 (405B version) achieves competitive performance against prominent

closed-source LLMs, such as GPT-4, GPT-4o, and Claude 3.5 Sonnet in various benchmarks (e.g., MMLU, GSM8k, and HumanEval). The pre-training of LLaMA (65B version) involves 2,048 A100-80G GPUs, whereas LLaMA-3.1 (405B version) involves more than 16,000 H100 GPUs.

• Mistral. The Mistral series [137, 138] consist of Mistral (7B), Mistral NeMo (12B), Mistral Large 2 (123B), and Mixtral (8×7B and 8×22B), which have been widely known for their strong performance on various mainstream benchmarks (e.g., MMLU and GSM8k). Mistral NeMo is featured with a long context window of 128K at the parameter scale of 12B. Although Mistral NeMo is trained with quantization awareness, it enables FP8 inference without sacrificing performance. Mistral Large 2 is the largest and most powerful model of the Mistral series, which supports 11 natural languages and more than 80 programming languages. Mixtral is a kind of sparse Mixture-of-Experts (SMoE) model that activates only part of the parameters during inference, making it more efficient compared to dense models of the same size.

• Gemma. Gemma [139, 140] is a series of lightweight, strong, and open models, consisting of Gemma-1 (2B and 7B) and Gemma-2 (2B, 9B, and 27B). During the pre-training stage, Gemma-2 2B, 9B, and 27B versions are trained on 2T, 8T, and 13T primarily English tokens, respectively. The largest version of Gemma-2 is trained on 6144 TPUv5p chips. Gemma-2 has achieved excellent performance in multiple benchmarks (e.g., ARC-c, MMLU, and GSM8k).

• Qwen. Qwen [141, 142] is an open-source large model series consisting of Qwen (raging from 7B to 72B), Qwen1.5 (raging from 0.5B to 110B), Qwen2 (ranging from 0.5B to 72B), and Qwen2.5 (ranging from 0.5B to 72B). Qwen2.5 is the newest LLM collection of Qwen, which is pre-trained on up to 18T tokens. Compared to Qwen2, Qwen2.5 demonstrates a significant increase in knowledge retention, as well as notable advancements in coding and mathematical abilities. Qwen2.5 has also shown large improvements in instruction following, long texts generation (over 8K tokens), structured data understanding and generation (e.g., JSON).

• GLM. GLM [143] is a series of LLMs featuring comprehensive capabilities in both English and Chinese. GLM has been upgraded to its fourth-generation model, GLM-4, with a parameter scale of up to 9B, possesses excellent conversational abilities. It has achieved excellent performance in evaluations from multiple perspectives including semantics, mathematics, reasoning, code, and knowledge. In addition to the base model GLM-4-9B, it has open-sourced human preference-aligned model GLM-4-9B-Chat, and long context conversational model GLM-4-9B-Chat-1M.

• Baichuan. Baichuan is a series of open-source bilingual LLMs and the latest version is Baichuan-2. Both Baichuan and Baichuan-2 have two available parameter sizes (7B and 13B). Baichuan supports both Chinese and English, with pre-training data reaching 1.2 trillion tokens. Furthermore, Baichuan-2 expands its pre-training data to 2.6 trillion tokens. Baichuan-2 surpasses Baichuan in all evaluation benchmarks, demonstrating excellent multilingual capabilities and showing potential for vertical applications in the domains such as law and healthcare (e.g., JEC-QA [144] and MedQA [145]).

## Links

- Continues in: [3.1 Publicly Available Model Checkpoints or APIs (part 2)](/papers/llm-survey/3-1-publicly-available-model-checkpoints-or-apis-part-2.md)
- Parent section: [3 RESOURCES OF LLMS](/papers/llm-survey/3-resources-of-llms.md)
- Previous section: [3 RESOURCES OF LLMS](/papers/llm-survey/3-resources-of-llms.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

---
type: Paper Section
title: "5.1.2 Instruction Tuning Strategies (part 1 of 2)"
description: "LLM Survey, 5 POST-TRAINING OF LLMS › 5.1 Instruction Tuning › 5.1.2 Instruction Tuning Strategies (part 1 of 2), pp. 32–33."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["5 POST-TRAINING OF LLMS", "5.1 Instruction Tuning", "5.1.2 Instruction Tuning Strategies"]
pages: [32, 33]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=32"
    title: "A Survey of Large Language Models, pp. 32–33"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.1.2 Instruction Tuning Strategies (part 1 of 2)

*A Survey of Large Language Models › 5 POST-TRAINING OF LLMS › 5.1 Instruction Tuning › 5.1.2 Instruction Tuning Strategies · pp. 32–33*

[p. 32]

Unlike pre-training, instruction tuning is often more efficient since only a moderate number of instances are used for training. Since instruction tuning can be considered as a supervised training process, its optimization is different from pre-training in several aspects [69], such as the training objective (i.e., sequence-to-sequence loss) and optimization configuration (e.g., smaller batch size and learning rate), which require special attention in practice. In addition to these optimization configurations, there are also four important aspects to consider for instruction tuning:

**Balancing the Data Distribution.** Since instruction tuning involves a mixture of different tasks, it is important to balance the proportion of different tasks during finetuning. A widely used method is the examples-proportional mixing strategy [82], i.e., combining all the datasets and sampling each instance equally from the mixed datasets. Furthermore, increasing the sampling ratio of high-quality collections (e.g., FLAN [67] and P3 [180]) can generally lead to performance improvement according to recent findings [69, 95]. Further, it is common to set a maximum cap to control the maximum number of examples that a dataset can contain during instruction tuning [82], which is set to prevent larger datasets from overwhelming the entire distribution [82, 95]. In practice, the maximum cap is typically set to several thousands or tens of thousands according to different datasets [67, 69]. Recently, it has been empirically found that existing instruction datasets (Table 3) mainly focus on enhancing LLMs’ capabilities in certain aspects, and a single dataset alone cannot lead to a comprehensive enhancement in model capacity [350]. Therefore, it is often suggested to use a mixture of existing instruction datasets to achieve a balanced improvement in different capacities, including NLP task data (e.g., FLAN v2 [351]),

[p. 33]

TABLE 9: Basic statistics of the required number of GPUs, tuning time, batch size (denoted as BS) per device (full tuning and LoRA tuning), and inference rate (the number of generated tokes per second). Our experiments are conducted based on two Linux servers having 8 A800-80G SXM4 GPUs with 6 NVSwitch and 8 3090-24G GPUs, respectively. The major difference between A800 and A100 lies in the NVLink interconnect speed. Thus, our estimations about training and inference efficiency would be slightly improved for A100, while the rest memory consumption would remain the same. For full tuning experiments, we use data parallel training, ZeRO Stage 3, BF16, and gradient checkpointing. Additionally, the LoRA tuning can be executed on one 80G GPU utilizing INT8 quantization with the rank setting set to 16. All the experiments are conducted with Alpaca-52K dataset by training LLaMA models three epochs. The max sequence length for both training settings is set to 512. The inference experiments are performed with the batch size set to 1.

| Models | A800#GPU | Full BS | Tuning Time | A800#GPU | LoRA BS | Tuning Time | A800 In #GPU | ference (16-bit #Token/s | ) 3090 Inf #GPU | erence (16-bit #Token/s | ) 3090 Inf #GPU | erence (8-bit) #Token/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| LLaMA (7B) | 2 | 8 | 3.0h | 1 | 80 | 3.5h | 1 | 36.6 | 1 | 24.3 | 1 | 7.5 |
| LLaMA (13B) | 4 | 8 | 3.1h | 1 | 48 | 5.1h | 1 | 26.8 | 2 | 9.9 | 1 | 4.5 |
| LLaMA (30B) | 8 | 4 | 6.1h | 1 | 24 | 14.3h | 1 | 17.7 | 4 | 3.8 | 2 | 2.6 |
| LLaMA (65B) | 16 | 2 | 11.2h | 1 | 4 | 60.6h | 2 | 8.8 | 8 | 2.0 | 4 | 1.5 |

chat data (e.g., ShareGPT [153]), and synthetic data (e.g., GPT4-Alpaca [352]).

**Combining Instruction Tuning and Pre-Training.** To make the tuning process more effective and stable, OPT-IML [95] incorporates pre-training data during instruction tuning, which can be regarded as regularization for model tuning. Further, instead of using a separate two-stage process (pre-training then instruction tuning), some studies attempt to train a model from scratch with a mixture of pre-training data (i.e., plain texts) and instruction tuning data (i.e., formatted datasets) using multi-task learning [82]. Specifically, GLM-130B [93] and Galactica [35] integrate instructionformatted datasets as a small proportion of the pre-training corpora to pre-train LLMs, which potentially achieves the advantages of pre-training and instruction tuning at the same time.

## Links

- Topic: [Instruction tuning](/topics/instruction-tuning.md)
- Continues in: [5.1.2 Instruction Tuning Strategies (part 2)](/papers/llm-survey/5-1-2-instruction-tuning-strategies-part-2.md)
- Parent section: [5.1 Instruction Tuning](/papers/llm-survey/5-1-instruction-tuning.md)
- Previous section: [5.1.1 Formatted Instance Construction](/papers/llm-survey/5-1-1-formatted-instance-construction-part-3.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

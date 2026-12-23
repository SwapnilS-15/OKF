---
type: Paper Section
title: "5.2.4 Alignment without RLHF (part 1 of 3)"
description: "LLM Survey, 5 POST-TRAINING OF LLMS › 5.2 Alignment Tuning › 5.2.4 Alignment without RLHF (part 1 of 3), p. 40."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["5 POST-TRAINING OF LLMS", "5.2 Alignment Tuning", "5.2.4 Alignment without RLHF"]
pages: [40, 40]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=40"
    title: "A Survey of Large Language Models, p. 40"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.2.4 Alignment without RLHF (part 1 of 3)

*A Survey of Large Language Models › 5 POST-TRAINING OF LLMS › 5.2 Alignment Tuning › 5.2.4 Alignment without RLHF · p. 40*

[p. 40]

Although RLHF has achieved great success in aligning the behaviors of LLMs with human values and preferences, it also suffers from notable limitations. First, RLHF needs to train multiple LMs including the model being aligned, the reward model, and the reference model at the same time, which is tedious in algorithmic procedure and memoryconsuming in practice. Besides, the commonly-used PPO algorithm in RLHF is rather complex and often sensitive to hyper-parameters. As an alternative, increasing studies explore to directly optimize LLMs to adhere to human preferences, using supervised fine-tuning without reinforcement learning [338].

**Overview.** The basic idea of non-RL alignment approaches is to directly fine-tune LLMs with supervised learning on high-quality alignment dataset. It basically assumes that response feedback or golden rules to avert unsafe behaviors have been injected or included in the specially curated alignment dataset, so that LLMs can directly learn aligned behav-

iors from these demonstration data via suitable fine-tuning strategies. Thus, to implement this approach, two key issues are the construction of alignment dataset and the design of fine-tuning loss. For the first issue, the alignment dataset can be automatically constructed by an aligned LLMs according to human-written safety principles [336] or refining existing examples using edits operations [385]. In addition, we can also reuse existing reward models to select highrated responses from existing human feedback data [371]. For the second issue, non-RL alignment approaches mainly fine-tune LLMs in a supervised learning way (the same as the original instruction tuning loss) on a high-quality alignment dataset, meanwhile auxiliary learning objectives can be used to enhance the alignment performance, e.g., ranking responses or contrasting instruction-response pairs.

**Alignment Data Collection.** The construction of alignment data is important to effectively align the behaviors of LLMs with human preferences. To collect high-quality alignment data, some work tries to reuse existing reward models to select high-rated responses, and others explore to leverage powerful LLMs (e.g., ChatGPT) or build a simulated environment to generate synthetic alignment examples. Next, we will discuss these three lines of research.

• Reward model based approaches. The reward model in RLHF has been trained to measure the alignment degree on the responses of LLMs. It is straightforward to leverage existing reward models to select high-quality responses as alignment data for subsequent fine-tuning. Based on this idea, RAFT [371] adopts reward models trained on human preference data to rank the responses of LLMs and collect those with higher rewards for supervised fine-tuning. In addition, the reward model can be also used to score model responses and assign them to different quality groups. Quark [386] sorts the responses of LLMs into different quantiles based on the reward scores. Each quantile is attached with a special reward token to represent the reward level of the quantile. Conditioned on the highest-reward tokens, LLMs are subsequently prompted to generate high-quality responses. Given an initial answer and the corresponding human feedback, ILF [387] first adopts LLMs to generate refined answers, then utilizes the reward model to select the answer that best matches the feedback for further training. As valuable resources for aligning LLMs, several reward models have been released, including DeBERTabase/large/xxlarge from OpenAssistant, Moss-7B from Fudan, and Flan-T5-xl from Stanford.

• LLM based generative approaches. Reward models help to select aligned data from model responses. However, training reward models itself necessitates substantial highquality human-labeled data, which is typically expensive and in short supply. In addition, although existing reward models can be reused, they might not be able to accurately capture the nonalignment behaviors in another separately trained LLM. Therefore, some work explores leveraging powerful LLMs to automatically generate human-aligned data. As a representative work, constitutional AI [369] proposes that human supervision comes from a set of principles

27. https://huggingface.co/OpenAssistant

28. https://github.com/OpenLMLab/MOSS-RLHF

29. https://huggingface.co/stanfordnlp/SteamSHP-flan-t5-xl

## Links

- Topic: [Alignment](/topics/alignment.md)
- Topic: [Reinforcement learning from human feedback (RLHF)](/topics/rlhf.md)
- Continues in: [5.2.4 Alignment without RLHF (part 2)](/papers/llm-survey/5-2-4-alignment-without-rlhf-part-2.md)
- Parent section: [5.2 Alignment Tuning](/papers/llm-survey/5-2-alignment-tuning.md)
- Previous section: [5.2.3 Reinforcement Learning from Human Feedback](/papers/llm-survey/5-2-3-reinforcement-learning-from-human-feedback-part-3.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

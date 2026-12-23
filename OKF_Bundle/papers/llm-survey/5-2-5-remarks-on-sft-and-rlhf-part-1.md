---
type: Paper Section
title: "5.2.5 Remarks on SFT and RLHF (part 1 of 2)"
description: "LLM Survey, 5 POST-TRAINING OF LLMS › 5.2 Alignment Tuning › 5.2.5 Remarks on SFT and RLHF (part 1 of 2), pp. 41–42."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["5 POST-TRAINING OF LLMS", "5.2 Alignment Tuning", "5.2.5 Remarks on SFT and RLHF"]
pages: [41, 42]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=41"
    title: "A Survey of Large Language Models, pp. 41–42"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.2.5 Remarks on SFT and RLHF (part 1 of 2)

*A Survey of Large Language Models › 5 POST-TRAINING OF LLMS › 5.2 Alignment Tuning › 5.2.5 Remarks on SFT and RLHF · pp. 41–42*

[p. 41]

As discussed in Section 5.1, instruction tuning is the process of training pre-trained language models with formatted

[p. 42]

demonstration data (instructions paired with desired outputs). At early exploration, instruction data was mainly collected from NLP tasks [67], while it has been now extended to more diverse supervision data that pairs input and output texts (e.g., the utterances of open-ended dialogues). Training with such paired texts is also called supervised finetuning (SFT) in the context of LLMs [66]. In this part, we mainly use the abbreviation SFT for discussion but not instruction tuning, due to the simplicity and popularity.

Since SFT and RLHF are two major adaptation tuning methods for LLMs, it is important to understand the connections and difference between them. Next, we make some discussions on this issue.

**Overall Comparison with RL Formulation**. Following the discussion in Section 5.2.3 (the part related to RL training), the text generation problem can be formulated as a decisionmaking process based on RL. Taking a prompt as input, the task of a LLM is to generate a text completion that appropriately responds to the prompt. This task would be completed step by step. At each step, an agent (i.e., LLM) will perform an action (i.e., generating a token) according to the policy (i.e., the generative probability distribution of LLM) conditioned on the current state (currently generated token sequence and other available context information). It is expected that a high-quality output text would be produced by the LLM, which can earn a large reward score based on the entire response. Overall, RLHF and SFT can be considered as two different training approaches to optimizing the above decision making process for LLMs. Specially, RLHF firstly learns the reward model, and then employs it to improve the LLM with RL training (e.g., PPO). As a comparison, SFT adopts a teacher-forcing approach, which directly optimizes the likelihood of a demonstration output. Such a token-level training way essentially does behavior cloning (a special algorithm of imitation learning [401]): it utilizes the expert’s action (i.e., the target token at each step) as the supervision label and directly learns to imitate the demonstrations from experts without specifying a reward model as in typical RL algorithms. To learn the desired policies, SFT adopts a “local” optimization way (i.e., tokenlevel loss) based on demonstration data, while RLHF takes a “global” optimization way (i.e., text-level loss) by involving human preference. More theoretical analysis about imitation learning and reinforcement learning can be referred to the related RL literature [401, 402].

**Pros and Cons of SFT**. SFT has been shown to be an effective approach to boosting the performance of LLMs on various benchmarks [67, 69, 152, 187], which can largely enhance the task generalization ability and flexibly endow specific functions (e.g., establishing the chatbot’s identity). More discussions about the usefulness of SFT can be found in Section 5.1.3. It has been widely recognized that SFT mainly unlocks the abilities but not inject new abilities into LLMs. Thus, it might become problematic when one tries to stimulate the non-endogenous abilities of LLMs via SFT. As a concrete scenario, it would potentially advocate the

hallucination behaviors when demonstration data is beyond the knowledge or ability scope of LLMs, e.g., training a LLM to answer questions about its unknown facts. An interesting viewpoint from John Schulman’s talk on RLHF [403] is that distilling superior models to train less capable models (e.g., prompting GPT-4 to generate the response as fine-tuning data) might increase the possibilities of generating the hallucinated texts, thus likely affecting the factual accuracy of LLMs. Furthermore, as a behavior cloning method, SFT aims to imitate the behaviors (without explorations) of the experts who construct the demonstration data. However, there often exist variations among different annotators on the writing styles, quality, and preferences of demonstration data, which tends to affect the learning performance of SFT. Thus, high-quality instruction data (but not the quantity) is the primary factor for effective training of LLMs during the SFT stage [99].

## Links

- Topic: [Instruction tuning](/topics/instruction-tuning.md)
- Topic: [Reinforcement learning from human feedback (RLHF)](/topics/rlhf.md)
- Continues in: [5.2.5 Remarks on SFT and RLHF (part 2)](/papers/llm-survey/5-2-5-remarks-on-sft-and-rlhf-part-2.md)
- Parent section: [5.2 Alignment Tuning](/papers/llm-survey/5-2-alignment-tuning.md)
- Previous section: [5.2.4 Alignment without RLHF](/papers/llm-survey/5-2-4-alignment-without-rlhf-part-3.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

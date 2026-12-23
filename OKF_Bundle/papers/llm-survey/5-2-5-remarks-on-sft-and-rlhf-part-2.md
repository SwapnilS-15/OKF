---
type: Paper Section
title: "5.2.5 Remarks on SFT and RLHF (part 2 of 2)"
description: "LLM Survey, 5 POST-TRAINING OF LLMS › 5.2 Alignment Tuning › 5.2.5 Remarks on SFT and RLHF (part 2 of 2), pp. 42–43."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["5 POST-TRAINING OF LLMS", "5.2 Alignment Tuning", "5.2.5 Remarks on SFT and RLHF"]
pages: [42, 43]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=42"
    title: "A Survey of Large Language Models, pp. 42–43"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.2.5 Remarks on SFT and RLHF (part 2 of 2)

*A Survey of Large Language Models › 5 POST-TRAINING OF LLMS › 5.2 Alignment Tuning › 5.2.5 Remarks on SFT and RLHF · pp. 42–43*

[p. 42]

**Pros and Cons of RLHF**. RLHF was early explored in the literature of deep RL [79], then borrowed to improve the capacity of language models (e.g., summarization [129]), and subsequently adopted as the fundamental technique to develop InstructGPT [66]. Recently, increasing evidence [99, 369] has demonstrated the effectiveness of RLHF in mitigating the harmful responses and enhancing the model capacity. Specially, LLaMA 2 has demonstrated that RLHF can improve both the helpfulness and harmlessness scores [99], and attributed this to a better human-LLM synergy for data annotation. They explain this reason in two major aspects as follows. First, since human annotators mainly provide preference annotations for RLHF, it can largely alleviate the discrepancies of annotators as that in SFT. Secondly, preference annotation is much easier than writing the demonstration data, and annotators can even judge the quality of more superior generations than those they create, making it possible to explore a broader state space beyond what can be demonstrated by human annotators. Another key point is that RLHF essentially encourages LLMs to learn correct policies by contrasting the self-generated responses (discriminating between good and bad responses). It no longer forces the model to imitate external demonstration data, and thus can mitigate the hallucination issues with SFT as discussed above. Actually, RLHF has been demonstrated to be an important approach to reduce the hallucination behaviors in GPT-4 [46]. However, RLHF inherits the drawbacks of classic RL algorithms, e.g., sample inefficiency and training instability. When adapted to LLMs, RLHF further relies on a strong SFT model as initial model checkpoint for efficiently achieving good performance. In addition, human annotators are involved in a complex iterative optimization process, in which a number of important details (e.g., the prompt selection, the schedule of reward model training and PPO training, and the settings of hyper-parameters) have important impact on the whole model performance.

Overall, SFT is particularly useful to increase the model capacity of pre-trained model checkpoints right after pre-training, while RLHF is promising to further improve the

thors’ opinions and experiences. Comments or corrections are welcome to enhance this part.

should be aware of the knowledge or ability of a LLM to be aligned. For example, LLaMA 2 adopts pre-trained chat model checkpoints to initialize reward models [99].

30. This part would be somehow subjective, mainly based on the au-

31. In RLHF, it seems to be also important that reward models

[p. 43]

model capacity of SFT models. However, RLHF has been difficult to implement, and far from well explored (according to public literature), and more improvements (e.g., efficient and reliable annotation [369] and simplified optimization [391]) are still needed for further research.

the Transformer architecture specially for natural language understanding, which also utilizes multi-task learning for jointly optimizing shared prompts. It has been shown to be useful in improving the model performance of different parameter scales on natural language understanding tasks.

## Links

- Previous part: [5.2.5 Remarks on SFT and RLHF (part 1)](/papers/llm-survey/5-2-5-remarks-on-sft-and-rlhf-part-1.md)
- Next section: [5.3 Parameter-Efficient Model Adaptation](/papers/llm-survey/5-3-parameter-efficient-model-adaptation.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

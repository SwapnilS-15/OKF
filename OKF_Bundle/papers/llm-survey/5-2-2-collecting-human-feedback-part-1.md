---
type: Paper Section
title: "5.2.2 Collecting Human Feedback (part 1 of 2)"
description: "LLM Survey, 5 POST-TRAINING OF LLMS › 5.2 Alignment Tuning › 5.2.2 Collecting Human Feedback (part 1 of 2), pp. 37–38."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["5 POST-TRAINING OF LLMS", "5.2 Alignment Tuning", "5.2.2 Collecting Human Feedback"]
pages: [37, 38]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=37"
    title: "A Survey of Large Language Models, pp. 37–38"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.2.2 Collecting Human Feedback (part 1 of 2)

*A Survey of Large Language Models › 5 POST-TRAINING OF LLMS › 5.2 Alignment Tuning › 5.2.2 Collecting Human Feedback · pp. 37–38*

[p. 37]

During the pre-training stage, LLMs are trained using the language modeling objective on a large-scale corpus. However, it cannot take into account the subjective and qualitative evaluations of LLM outputs by humans (called human feedback in this survey). High-quality human feedback is extremely important for aligning LLMs with human preferences and values. In this part, we discuss how to select a team of human labelers for feedback data collection.

**Human Labeler Selection.** In existing work, the dominant method for generating human feedback data is human annotation [66, 116, 365]. This highlights the critical role of selecting appropriate human labelers. To provide highquality feedback, human labelers are supposed to have a qualified level of education and excellent proficiency in English. For example, Sparrow [116] requires human labelers

to be UK-based native English speakers who have obtained at least an undergraduate-level educational qualification. Even then, several studies [365] have found that there still exists a mismatch between the intentions of researchers and human labelers, which may lead to low-quality human feedback and cause LLMs to produce unexpected output. To address this issue, InstructGPT [66] further conducts a screening process to filter labelers by assessing the agreement between human labelers and researchers. Specifically, researchers first label a small amount of data and then measure the agreement between themselves and human labelers. The labelers with the highest agreement will be selected to proceed with the subsequent annotation work. In some other work [368], “super raters” are used to ensure the high quality of human feedback. Researchers evaluate the performance of human labelers and select a group of well-performing human labelers (e.g., high agreement) as super raters. The super raters will be given priority to collaborate with the researchers in the subsequent study. When human labelers annotate the output of LLMs, it is helpful to specify detailed instructions and provide instant guidance for human labelers, which can further regulate the annotation of labelers.

**Human Feedback Collection.** In existing work, there are mainly three kinds of approaches to collecting feedback and preference data from human labelers.

• Ranking-based approach. In early work [365], human labelers often evaluate model-generated outputs in a coarsegrained manner (i.e., only selecting the best) without taking into account more fine-grained alignment criteria. Nonetheless, different labelers may hold diverse opinions on the selection of the best candidate output, and this method disregards the unselected samples, which may lead to inaccurate or incomplete human feedback. To address this issue, subsequent studies [116] introduce the Elo rating system to derive the preference ranking by comparing candidate outputs. The ranking of outputs serves as the training signal that guides the model to prefer certain outputs over others, thus inducing outputs that are more reliable and safer.

• Question-based approach. Further, human labelers can provide more detailed feedback by answering certain questions designed by researchers [81], covering the alignment criteria as well as additional constraints for LLMs. Specially, in WebGPT [81], to assist the model in filtering and utilizing relevant information from retrieved documents, human labelers are required to answer questions with multiple options about whether the retrieved documents are useful for answering the given input.

• Rule-based approach. Many studies also develop rulebased methods to provide more detailed human feedback. As a typical case, Sparrow [116] not only selects the response that labelers consider the best but also uses a series of rules to test whether model-generated responses meet the alignment criteria of being helpful, correct, and harmless. In this way, two kinds of human feedback data can be obtained: (1) the response preference feedback is obtained by comparing the quality of model-generated output in pairs, and (2) the rule violation feedback is obtained by collecting the assessment from human labelers (i.e., a score indicating to what extent the generated output has violated the rules).

[p. 38]

**Supervised Fine-tuning**

Prompts
Training with demonstration data
Human
🔥
Annotator
Demonstrations
Pre-trained LM
Demonstration Data
Reward Model Training
🔥
Prompts        LM Outputs
Reward
🧊
Model
Pre-trained LM
Human Feedback
Ranking        Training with feedback data
RL Fine-tuning
🧊
Reward
🔥
Model
Prompts
Aligned LM
😊/😞
LM Outputs        Training with RL algorithm (PPO)
Reward

Fig. 12: The workflow of the RLHF algorithm.

Furthermore, GPT-4 [46] utilizes a set of zero-shot classifiers (based on GPT-4 itself) as rule-based reward models, which can automatically determine whether the model-generated outputs violate a set of human-written rules.

## Links

- Topic: [Reinforcement learning from human feedback (RLHF)](/topics/rlhf.md)
- Continues in: [5.2.2 Collecting Human Feedback (part 2)](/papers/llm-survey/5-2-2-collecting-human-feedback-part-2.md)
- Parent section: [5.2 Alignment Tuning](/papers/llm-survey/5-2-alignment-tuning.md)
- Previous section: [5.2.1 Background and Criteria for Alignment](/papers/llm-survey/5-2-1-background-and-criteria-for-alignment.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

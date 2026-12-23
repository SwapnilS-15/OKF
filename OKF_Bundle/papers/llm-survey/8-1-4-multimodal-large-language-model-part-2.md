---
type: Paper Section
title: "8.1.4 Multimodal Large Language Model (part 2 of 3)"
description: "LLM Survey, 8 APPLICATIONS › 8.1 LLM for Research Community › 8.1.4 Multimodal Large Language Model (part 2 of 3), p. 74."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["8 APPLICATIONS", "8.1 LLM for Research Community", "8.1.4 Multimodal Large Language Model"]
pages: [74, 74]
part: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=74"
    title: "A Survey of Large Language Models, p. 74"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.1.4 Multimodal Large Language Model (part 2 of 3)

*A Survey of Large Language Models › 8 APPLICATIONS › 8.1 LLM for Research Community › 8.1.4 Multimodal Large Language Model · p. 74*

[p. 74]

• Evaluation perspectives. The evaluation tasks for MLLMs can be categorized into two main types: perception and cognition tasks. Specifically, perception tasks aim to assess the model’s abilities in understanding the basic semantics of the image content, while cognition tasks evaluate models with more complex tasks that require reasoning based on perception results. The perception ability is typically evaluated through classification tasks about attributes of image (e.g., topic and style) and object (e.g., existence and color) or OCR-related tasks, based on existing datasets or new datasets derived from existing images with annotations by humans or LLMs [839–842]. A notable perception issue is hallucination [843], where the model’s responses contain inconsistent content with the image. Among existing studies about hallucination in MLLMs [837, 844, 845], object hallucination [846] has received much research attention. To conduct a stable, robust evaluation of object hallucination, POPE [847] proposes a polling-based object probing approach for converting object recognition into a series of binary questions, and the results indicate that current MLLMs often struggle with object hallucination. Cognition tasks, on the other hand, require MLLMs to perform reasoning based on image perception. A common reasoning task is visual question answering (VQA), where models answer questions about images that demand reasoning about spatial relationships [848], general knowledge [849], or scene text [850]. To fully explore the capabilities of MLLMs, HallusionBench [851] collects 200 sophisticated visual dependent or supplement questions, on which even the most advanced MLLMs like LLaVA-1.5 [834] and GPT-4V [133] fail to achieve good performance.

• Evaluation paradigms. The responses of MLLMs can be evaluated either in a closed-ended or an open-ended manner. Traditional multimodal tasks often rely on a closedended evaluation framework, where the assessment is based on the exact match between the model’s response and the ground-truth answer. Examples include the VQA score [852] for visual question answering tasks and the CIDEr [853] score for captioning tasks. However, MLLMs generate responses in an open-ended way, which may contain the correct answer but not exactly match the ground-truth perfectly. This discrepancy can lead to the underestimation of the model’s performance in previous evaluation paradigms. To address this issue, recent approaches have incorporated humans or LLMs as evaluators [832]. For instance, MM-Bench [841] employs ChatGPT to align the model responses with the most relevant option in a set of multiple-choice

questions. Similarly, LLaVA [854] utilizes GPT-4 for evaluating MLLMs’ output, where GPT-4 takes the generated image captions and object bounding boxes as visual inputs for assessment. Such open-ended evaluation methods can improve assessment accuracy while incurring higher costs due to the involvement of humans or LLMs.

• Evaluation benchmarks. To facilitate a more thorough evaluation of MLLMs, various benchmarks have been developed. Part of them collect existing vision-language tasks for comprehensive evaluation. For instance, LVLM-eHub [855] aggregates 47 existing text-related visual tasks to assess six distinct capabilities of MLLMs, and Reform-Eval [856] takes this a step further by standardizing questions from existing benchmarks into a uniform format and discusses how the backbone models influence MLLMs’ performance. In addition to incorporating existing tasks, several work also derives new questions annotated by humans or with the help of LLMs. MME [842] creates a dataset by pairing images from public sources with manually-collected text instructions for perception and cognition evaluations. MMBench [841] transforms these instructions into multiplechoice questions and introduces CircularEval to ensure evaluation consistency. SEED-Bench [857] further considers temporal understanding tasks and enlarges the evaluation scale to 19K multiple-choice questions with the assistance of LLMs. MM-Vet [858] presents more complex tasks to assess the integrated multimodal capabilities of MLLMs. It starts by defining six essential multimodal abilities and then creates intricate questions by combining multiple abilities. In summary, the above benchmarks collectively contribute to the comprehensive evaluation and improved development of MLLMs.

**Key Points for Improving MLLMs.** To develop capable MLLMs, we continue to discuss three key points to improve the model capacities, from the perspectives of instruction data, training strategy, and safety and alignment.

## Links

- Previous part: [8.1.4 Multimodal Large Language Model (part 1)](/papers/llm-survey/8-1-4-multimodal-large-language-model-part-1.md)
- Continues in: [8.1.4 Multimodal Large Language Model (part 3)](/papers/llm-survey/8-1-4-multimodal-large-language-model-part-3.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

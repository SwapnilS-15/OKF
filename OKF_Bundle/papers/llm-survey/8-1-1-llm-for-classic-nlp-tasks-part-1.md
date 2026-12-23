---
type: Paper Section
title: "8.1.1 LLM for Classic NLP Tasks (part 1 of 2)"
description: "LLM Survey, 8 APPLICATIONS › 8.1 LLM for Research Community › 8.1.1 LLM for Classic NLP Tasks (part 1 of 2), p. 70."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["8 APPLICATIONS", "8.1 LLM for Research Community", "8.1.1 LLM for Classic NLP Tasks"]
pages: [70, 70]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=70"
    title: "A Survey of Large Language Models, p. 70"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.1.1 LLM for Classic NLP Tasks (part 1 of 2)

*A Survey of Large Language Models › 8 APPLICATIONS › 8.1 LLM for Research Community › 8.1.1 LLM for Classic NLP Tasks · p. 70*

[p. 70]

As pre-trained language models (e.g., BERT) have originated in the field of NLP, the technical advances of language models has an important impact on the research of NLP. In this part, we discuss the application of LLMs on five kinds of classic NLP tasks, including word-level, sentence-level, sequence tagging, relation extraction, and text generation tasks, which had been the foundation of many existing NLP systems and applications. Note that we do not intend to comprehensively cover all NLP tasks, but instead try to analyze the impact of LLMs for fundamental NLP research through the basic tasks. We also omit the discussion of several tasks (e.g., language modeling) that have been discussed early in this survey.

**Word/Sentence-level Tasks.** As long-standing NLP tasks, word-level (e.g., word clustering [750] and sense disambiguation [751]) and sentence-level tasks (sentence matching [752] and sentiment classification [753]) have been widely studied in the literature and applied in real-world platforms. To solve these tasks, the key is to accurately understand the semantic information about the words or sentences. As rich high-quality labeled data about these tasks has been accumulated so far, existing work [23, 39] finds that small language models can achieve very good

or domains, but instead demonstrating the use or impact of LLMs via these selected examples.

performance by fine-tuning on it. Recent studies [55, 754] have also tested the performance of LLMs on these tasks, showing that LLMs can also perform well via in-context learning (with very few examples). Whereas, as small models can be specially optimized on these tasks to learn the specific task requirement and domain knowledge, full-data fine-tuned small models can mostly outperform LLMs using in-context learning on several classic tasks [755, 756], e.g., semantic matching and sentiment analysis.

**Sequence Tagging.** The sequence tagging tasks, e.g., named entity recognition (NER) [757] and part-of-speech (POS) tagging [758], are also fundamental tasks. Typically, such tasks require assigning each token in the input sequence a proper semantic category label, e.g., the classic B-I-O (Beginning, Inside and Outside) tagging scheme for NER tasks. In the era of deep learning, early efforts [759, 760] mainly integrate the learned sequence representations (e.g., using CNN, LSTM, and BERT) into the classic conditional random field model (CRF), which performs the tagging task based on structural prediction. Recently, researchers have tested the performance of LLMs in sequence tagging tasks, but observed that LLMs still face challenges in solving them using in-context learning [755], especially for special categories with ambiguous or rare names, e.g., the “MISC” (miscellaneous entity) and “ORG” (organization) classes. A possible reason is that LLMs may misunderstand the meanings of these classes in the human-annotated dataset, making it difficult to accurately understand their semantics according to the instruction and limited examples in the context.

**Information Extraction.** The information extraction task focuses on automatically extracting useful structured information from unstructured text data, such as relation extraction [761] and event extraction [762], which is also a crucial task relating to many NLP applications. Typically, previous studies formulate this task as a text classification task or a sequential labeling task. As information extraction often needs to accurately understand and process complex semantic relations (multiple relations within one sentence), incontext learning with LLMs typically underperform stateof-the-art full-data fine-tuning methods [763, 764]. Whereas, it is shown that enabling collaboration between LLMs and small models can further boost the performance of specific tasks [764, 765]. In addition, a recent study [766] also reveals that LLMs can achieve competitive zero-shot performance for information extraction with a two-stage workflow, making this approach attractive in future applications.

**Text Generation.** Text generation tasks, e.g., machine translation [626] and automatic summarization [550], are longstanding NLP tasks that have been widely studied, and there have been a number of deployed products and systems based on fine-tuned small models [309, 767]. Since the pre-training of LLMs is established on text prediction, they exhibit strong language generation abilities as commercial products [629] and humans [630], with the help of proper prompts [768, 769]. Additionally, LLMs are flexible to effectively handle special requirement in real-world application scenarios, e.g., document-level translation [770], and also enable natural language interaction with users to further improve the generation quality [771]. Despite the above

43. Note that we don’t aim to cover all the related research directions

## Links

- Continues in: [8.1.1 LLM for Classic NLP Tasks (part 2)](/papers/llm-survey/8-1-1-llm-for-classic-nlp-tasks-part-2.md)
- Parent section: [8.1 LLM for Research Community](/papers/llm-survey/8-1-llm-for-research-community.md)
- Previous section: [8.1 LLM for Research Community](/papers/llm-survey/8-1-llm-for-research-community.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

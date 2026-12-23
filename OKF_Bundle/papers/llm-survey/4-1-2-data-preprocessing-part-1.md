---
type: Paper Section
title: "4.1.2 Data Preprocessing (part 1 of 3)"
description: "LLM Survey, 4 PRE-TRAINING › 4.1 Data Collection and Preparation › 4.1.2 Data Preprocessing (part 1 of 3), pp. 18–19."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["4 PRE-TRAINING", "4.1 Data Collection and Preparation", "4.1.2 Data Preprocessing"]
pages: [18, 19]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=18"
    title: "A Survey of Large Language Models, pp. 18–19"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.1.2 Data Preprocessing (part 1 of 3)

*A Survey of Large Language Models › 4 PRE-TRAINING › 4.1 Data Collection and Preparation › 4.1.2 Data Preprocessing · pp. 18–19*

[p. 18]

After collecting a large amount of text data, it is essential to preprocess the data for constructing the pre-training corpus, especially removing noisy, redundant, irrelevant, and potentially toxic data [56, 64, 227], which may largely affect the capacity and performance of LLMs. To facilitate the data processing, a recent study [228] proposes a useful data processing system for LLMs, named Data-Juicer, which provides over 50 processing operators and tools. In this part, we review the detailed data preprocessing strategies to improve the quality of the collected data [64, 78, 112]. A typical pipeline of preprocessing the pre-training data for LLMs has been illustrated in Figure 7.

**Filtering and Selection.** To remove low-quality data from the collected corpus, existing work generally adopts two approaches, namely classifier-based and heuristic-based. The former approach trains a selection classifier based on highquality texts and leverages it to identify and filter out low-

quality data. Typically, these methods train a binary classifier using positive instances that are: well-curated data (e.g., Wikipedia pages) [55, 56, 112], high-quality synthesized data [135, 229–231], or a combination of both. They sample candidate data as negative instances and predict the score that measures the quality of each data example. However, several studies [64, 112] find that a classifier-based approach may result in the unintentional removal of high-quality texts in dialectal, colloquial, and sociolectal languages, which potentially leads to bias in the pre-training corpus and diminishes the corpus diversity. As the second approach, several studies, such as BLOOM [78] and Gopher [64], employ heuristic-based approaches to eliminate low-quality texts through a set of well-designed rules, which can be summarized as follows:

• Language based filtering. If a LLM would be mainly used in the tasks of certain languages, the text in other languages can be filtered.

• Metric based filtering. Evaluation metrics about the generated texts, e.g., perplexity, can be employed to detect and remove unnatural sentences.

• Statistic based filtering. Statistical features of a corpus, e.g., the punctuation distribution, symbol-to-word ratio, and sentence length, can be utilized to measure the text quality and filter the low-quality data.

• Keyword based filtering. Based on specific keyword set, the noisy or unuseful elements in the text, such as HTML tags, hyperlinks, boilerplates, and offensive words, can be identified and removed. In addition to the above methods, LLMs (especially relatively small models) can be also employed for data selection, either by computing perplexity [232] or directly prompting LLMs [233] for measuring the sample importance. However, using LLMs is unavoidably computationally intensive for large-scale data selection.

**De-duplication.** Existing work [234] has found that duplicate data in a corpus would reduce the diversity of language models, which may cause the training process to become unstable and thus affect the model performance. Therefore, it is necessary to de-duplicate the pre-training corpus. Specially, de-duplication can be performed at different granularities, including sentence-level, document-level, and dataset-level de-duplication. First, low-quality sentences that contain repeated words and phrases should be removed, as they may introduce repetitive patterns in language modeling [235]. At the document level, existing studies mostly rely on the overlap ratio of surface features (e.g., words and n-grams overlap) between documents to detect and remove duplicate documents containing similar contents [57, 64, 78, 236]. Furthermore, to avoid the dataset contamination problem, it is also crucial to prevent the overlap between the training and evaluation sets [56], by removing the possible duplicate texts from the training set. It has been shown that the three levels of de-duplication are useful to improve the training of LLMs [56, 237], which should be jointly used in practice.

**Privacy Reduction.** Thus, it is necessary to remove the personally identifiable information (PII) from the pre-training corpus. One direct and effective approach is to employ

[p. 19]

Privacy Reduction        Tokenization        Ready to
Raw Corpus        Filtering & Selection        De-duplication
pre-train!
Detect Personality
Reuse Existing
Language Filtering
Sentence-level
Identifiable
Tokenizer
Metric Filtering
Document-level
Information (PII)
SentencePiece
Set-level
Statistic Filtering
Remove PII
Byte-level BPE
Keyword Filtering
Encode('[Somebody] is
Alice is writing a paper about        32, 145, 66, 79, 12, 56, ...
Alice is writing a paper about
Replace('Alice') is
LLMs. #$^& Alice is writing
LLMs. Alice is writing a paper
writing a paper about LLMs.
writing a paper about LLMs.')
a paper about LLMs.
about LLMs.

Fig. 7: An illustration of a typical data preprocessing pipeline for pre-training large language models.

## Links

- Topic: [Privacy and security](/topics/privacy.md)
- Topic: [Self-supervised pre-training](/topics/self-supervised-pretraining.md)
- Continues in: [4.1.2 Data Preprocessing (part 2)](/papers/llm-survey/4-1-2-data-preprocessing-part-2.md)
- Parent section: [4.1 Data Collection and Preparation](/papers/llm-survey/4-1-data-collection-and-preparation.md)
- Previous section: [4.1.1 Data Source](/papers/llm-survey/4-1-1-data-source-part-2.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

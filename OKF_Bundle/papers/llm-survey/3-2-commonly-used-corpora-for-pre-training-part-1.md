---
type: Paper Section
title: "3.2 Commonly Used Corpora for Pre-training (part 1 of 2)"
description: "LLM Survey, 3 RESOURCES OF LLMS › 3.2 Commonly Used Corpora for Pre-training (part 1 of 2), pp. 13–14."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["3 RESOURCES OF LLMS", "3.2 Commonly Used Corpora for Pre-training"]
pages: [13, 14]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=13"
    title: "A Survey of Large Language Models, pp. 13–14"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.2 Commonly Used Corpora for Pre-training (part 1 of 2)

*A Survey of Large Language Models › 3 RESOURCES OF LLMS › 3.2 Commonly Used Corpora for Pre-training · pp. 13–14*

[p. 13]

In contrast to earlier PLMs, LLMs which consist of a significantly larger number of parameters require a higher volume of training data that covers a broad range of content. For this need, there are increasingly more accessible training datasets that have been released for research. In this section, we will briefly summarize several widely used corpora for training LLMs. Based on their content types, we categorize these corpora into five groups: web pages, books, Wikipedia, code, and others.

**Web pages.** Web pages are a primary data source for training language models.

• CommonCrawl. CommonCrawl [168] is one of the largest open-source web crawling databases, containing a petabyte-scale data volume, which has been widely used as training data for existing LLMs. As the whole dataset is very large, existing studies mainly extract subsets of web pages from it within a specific period or specific needs (e.g., extracting mathematical texts). However, due to the widespread existence of noisy and low-quality information in web page data, it is necessary to perform data preprocessing before usage. One commonly used toolkit for cleaning CommonCrawl is CC-Net [169], which is developed by

Facebook and has been used in processing datasets like RedPajama-Data [170].

• C4. The Colossal Clean Crawled Corpus (C4) includes five variants, namely en (806G), en.noclean (6T), realnewslike (36G), webtextlike (17G), and multilingual (38T). The en version has been utilized for pre-training T5 [82], LaMDA [68], Gopher [64], and UL2 [89]. The multilingual C4, also called mC4, has been used in mT5 [83].

• RedPajama-Data. RedPajama-Data [170] is a publicly available comprehensive web dataset, comprising 100 billion documents from Common Crawl. It has been cleaned, filtered, and deduplicated using the CCNet tool, resulting in approximately 30T tokens, which is available for download on Hugging Face. RedPajama-Data is a multilingual dataset that includes five languages: English, French, Spanish, German, and Italian. Additionally, it offers over 40 quality labels, making it feasible to filter or reweight the dataset according to specific criteria. The dataset is continuously updated and maintained, with all data processing scripts open-sourced on GitHub for convenient use.

• RefinedWeb. RefinedWeb [171] is a web dataset obtained through rigorous selection and deduplication based on data from Common Crawl, encompassing all Common Crawl web records from 2008 to June 2023, totaling around 5T tokens. The open-source portion consists of 600B tokens, with a data size of approximately 500GB. After decompression, it requires 2.8TB of local storage space and is available for download on Hugging Face. This dataset serves as the primary training dataset for the open-source large language model Falcon.

• WebText. WebText [26] is a well-known corpus composed of highly upvoted links from Reddit, a social media platform that enables users to submit links and text posts, but it is not publicly available. As a surrogate, there is a readily accessible open-source alternative called OpenWeb-Text [162].

**Books & Academic Data.** Books and academic data contains a wealth of world knowledge and linguistic information, serving as a high-quality corpus for model learning.

• Book Data. BookCorpus [158] is a commonly used dataset in previous small-scale models (e.g., GPT [122] and GPT-2 [26]), consisting of over 11,000 books covering a wide range of topics and genres (e.g., novels and biographies). Another large-scale book corpus is Project Gutenberg [159], consisting of over 70,000 literary books including novels, essays, poetry, drama, history, science, philosophy, and other types of works in the public domain. It is currently one of the largest open-source book collections, which is used in training of MT-NLG [113] and LLaMA [57]. As for Books1 [55] and Books2 [55] used in GPT-3 [55], they are much larger than BookCorpus but have not been publicly released so far.

• Academic Data. In addition to book data, scientific publication data such as paper is also important for model pre-training. arXiv Dataset [172] is a corpus of 1.7 million academic papers, covering a wide range of papers in the fields of physics, mathematics, and computer science. S2ORC [173] is a corpora that consists of 136M academic

20. https://platform.openai.com/docs/models/overview

21. https://www.tensorflow.org/datasets/catalog/c4

[p. 14]

papers collected by Semantic Scholar. It also releases a derivative dataset peS2o [174], which contains about 42B tokens.

## Links

- Topic: [Self-supervised pre-training](/topics/self-supervised-pretraining.md)
- Continues in: [3.2 Commonly Used Corpora for Pre-training (part 2)](/papers/llm-survey/3-2-commonly-used-corpora-for-pre-training-part-2.md)
- Parent section: [3 RESOURCES OF LLMS](/papers/llm-survey/3-resources-of-llms.md)
- Previous section: [3.1 Publicly Available Model Checkpoints or APIs](/papers/llm-survey/3-1-publicly-available-model-checkpoints-or-apis-part-3.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

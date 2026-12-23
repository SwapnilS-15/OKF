---
type: Paper Section
title: "4.1.1 Data Source (part 1 of 2)"
description: "LLM Survey, 4 PRE-TRAINING › 4.1 Data Collection and Preparation › 4.1.1 Data Source (part 1 of 2), pp. 17–18."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["4 PRE-TRAINING", "4.1 Data Collection and Preparation", "4.1.1 Data Source"]
pages: [17, 18]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=17"
    title: "A Survey of Large Language Models, pp. 17–18"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.1.1 Data Source (part 1 of 2)

*A Survey of Large Language Models › 4 PRE-TRAINING › 4.1 Data Collection and Preparation › 4.1.1 Data Source · pp. 17–18*

[p. 17]

To develop a capable LLM, it is key to collect a large amount of natural language corpus from various data sources. Existing LLMs mainly leverage a mixture of diverse public textual datasets as the pre-training corpus. Figure 6 shows the distribution of the sources of pre-training data for a number of representative LLMs.

The source of pre-training corpus can be broadly categorized into two types: general data and specialized data. General data, such as webpages, books, and conversational text, is utilized by most LLMs [55, 56, 90] due to its large, diverse, and accessible nature, which can enhance the language modeling and generalization abilities of LLMs. In light of the impressive generalization capabilities exhibited by LLMs, there are also studies that extend their pre-training corpus to more specialized datasets, such as multilingual data, scientific data, and code, endowing LLMs with specific task-solving capabilities [35, 56, 86]. In what follows, we describe these two types of pre-training data sources and their effects on LLMs. For a detailed introduction to the commonly used corpus, one can refer to Section 3.2.

**General Text Data.** As we can see in Figure 6, the vast majority of LLMs adopt general-purpose pre-training data, such as webpages, books, and conversational text, which provides rich text sources on a variety of topics. Next, we briefly summarize three important kinds of general data.

• Webpages. Owing to the proliferation of the Internet, various types of data have been created, which enables LLMs to gain diverse linguistic knowledge and enhance their generalization capabilities [26, 82]. For convenient use of these data resources, a large amount of data is crawled from the web in previous work, such as CommonCrawl [168]. However, the crawled web data tends to contain both high-quality text, such as Wikipedia and lowquality text, like spam mail, thus it is important to filter and process webpages for improving the data quality.

• Conversation text. Conversation data can enhance the

conversational competence of LLMs [90] and potentially improve their performance on a range of question-answering tasks [56]. Researchers can utilize subsets of public conversation corpus (e.g., PushShift.io Reddit corpus) [163, 217] or collect conversation data from online social media. Since online conversational data often involves discussions among multiple participants, an effective processing way is to transform a conversation into a tree structure, where the utterance is linked to the one it responds to. In this way, the multi-party conversation tree can be divided into multiple sub-conversations, which can be collected in the pre-training corpus. Furthermore, a potential risk is that the excessive integration of dialogue data into LLMs may result in a side effect [90]: declarative instructions and direct interrogatives are erroneously perceived as the beginning of conversations, thus leading to a decline in the efficacy of the instructions.

• Books. Compared to other corpus, books provide an important source of formal long texts, which are potentially beneficial for LLMs to learn linguistic knowledge, model long-term dependency, and generate narrative and coherent texts. To obtain open-source book data, existing studies usually adopt the Books3 and Bookcorpus2 datasets, which are available in the Pile dataset [166].

**Specialized Text Data.** Specialized datasets are useful to improve the specific capabilities of LLMs on downstream tasks. Next, we introduce three kinds of specialized data.

• Multilingual text. In addition to the text in the target language, integrating a multilingual corpus can enhance the multilingual abilities of language understanding and generation. For example, BLOOM [78] and PaLM [56] have curated multilingual data covering 46 and 122 languages, respectively, within their pre-training corpora. FLM [102] mixes Chinese and English corpora in nearly equal proportions. These models demonstrate impressive performance in multilingual tasks, such as translation, multilingual summarization, and multilingual question answering, and achieve comparable or superior performance to the state-of-the-

[p. 18]

art models that are fine-tuned on the corpus in the target language(s).

## Links

- Topic: [PaLM](/topics/palm.md)
- Topic: [Self-supervised pre-training](/topics/self-supervised-pretraining.md)
- Continues in: [4.1.1 Data Source (part 2)](/papers/llm-survey/4-1-1-data-source-part-2.md)
- Parent section: [4.1 Data Collection and Preparation](/papers/llm-survey/4-1-data-collection-and-preparation.md)
- Previous section: [4.1 Data Collection and Preparation](/papers/llm-survey/4-1-data-collection-and-preparation.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

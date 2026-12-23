---
type: Paper Section
title: "1 INTRODUCTION (part 1 of 4)"
description: "LLM Survey, 1 INTRODUCTION (part 1 of 4), pp. 1–2."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["1 INTRODUCTION"]
pages: [1, 2]
part: [1, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=1"
    title: "A Survey of Large Language Models, pp. 1–2"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 1 INTRODUCTION (part 1 of 4)

*A Survey of Large Language Models › 1 INTRODUCTION · pp. 1–2*

[p. 1]

“The limits of my language mean the limits of my world.”

—Ludwig Wittgenstein

L

ANGUAGE is a prominent ability in human beings to express and communicate, which develops in early childhood and evolves over a lifetime [3, 4]. Machines, however, cannot naturally grasp the abilities of understanding and communicating in the form of human language, unless equipped with powerful artificial intelligence (AI) algorithms. It has been a longstanding research challenge to achieve this goal, to enable machines to read, write, and communicate like humans [5].

Technically, language modeling (LM) is one of the major approaches to advancing language intelligence of machines. In general, LM aims to model the generative likelihood of word sequences, so as to predict the probabilities of future (or missing) tokens. The research of LM has received

✦

extensive attention in the literature, which can be divided into four major development stages:

• Statistical language models (SLM). SLMs [6–9] are developed based on statistical learning methods that rose in the 1990s. The basic idea is to build the word prediction model based on the Markov assumption, e.g., predicting the next word based on the most recent context. The SLMs with a fixed context length n are also called n-gram language models, e.g., bigram and trigram language models. SLMs have been widely applied to enhance task performance in information retrieval (IR) [10, 11] and natural language processing (NLP) [12–14]. However, they often suffer from the curse of dimensionality: it is difficult to accurately estimate high-order language models since an exponential number of transition probabilities need to be estimated. Thus, specially designed smoothing strategies such as backoff estimation [15] and Good–Turing estimation [16] have been introduced to alleviate the data sparsity problem.

• Neural language models (NLM). NLMs [1, 17, 18] characterize the probability of word sequences by neural networks, e.g., multi-layer perceptron (MLP) and recurrent neural networks (RNNs). As a remarkable contribution, the work in [1] introduced the concept of distributed representation of words and built the word prediction function conditioned on the aggregated context features (i.e., the distributed word vectors). By extending the idea of learning effective features for text data, a general neural network approach was developed to build a unified, end-to-end solution for

• Version: v18 (major update on March 7, 2026).

• GitHub link: [https://github.com/RUCAIBox/LLMSurvey](https://github.com/RUCAIBox/LLMSurvey)

• Chinese book link: lmbook-zh.github.io

• † Corresponding Author.

• \* K. Zhou and J. Li contribute equally to this work.

• The authors are mainly with Gaoling School of Artificial Intelligence and School of Information, Renmin University of China, Beijing, China; Jian-Yun Nie is with DIRO, Universit´e de Montr´eal, Canada. Contact e-mail: batmanfly@gmail.com

• The authors of this survey paper reserve all the copyrights of the figures/tables, and any use of these materials for publication purpose must be officially granted by the survey authors.

[p. 2]

GPT-4
LLaMA
ChatGPT
GPT-4
InstructGPT
LLaMA
Codex
ChatGPT
GPT-3
T5
InstructGPT
GPT-2
T5     GPT-3        Codex
GPT-1
BERT
Time
Time
(a) Query=”Language Model”
(b) Query=”Large Language Model”

Fig. 1: The trends of the cumulative numbers of arXiv papers that contain the keyphrases “language model” (since June 2018) and “large language model” (since October 2019), respectively. The statistics are calculated using exact match by querying the keyphrases in title or abstract by months. We set different x-axis ranges for the two keyphrases, because “language models” have been explored at an earlier time. We label the points corresponding to important landmarks in the research progress of LLMs. A sharp increase occurs after the release of ChatGPT: the average number of published arXiv papers that contain “large language model” in title or abstract goes from 0.40 per day to 8.58 per day (Figure 1(b)).

General-purpose
task solver
Transferable
NLP task solver
Task-agnostic
GPT-3/4!ChatGPT!Claude
Scaling language models
feature learner
Task
Specific task
ELMO!BERT!GPT-1/2
Prompt based completion
solving
helper
Context-aware representations
Solve various real-world tasks
Word2vec (NPLM)!NLPS
capacity
Pre-training + fine-tuning
Static word representations
n-gram models
LLM
Solve various NLP tasks
Neural context modeling
Statistical methods
Pre-trained LM
Solve typical NLP tasks
Probability estimation
Assist in specific tasks
Neural LM
Statistical LM
1990s        2013        2018        2020

## Links

- Topic: [BERT](/topics/bert.md)
- Topic: [ChatGPT](/topics/chatgpt.md)
- Topic: [Large language model (LLM)](/topics/large-language-model.md)
- Continues in: [1 INTRODUCTION (part 2)](/papers/llm-survey/1-introduction-part-2.md)
- Previous section: [Abstract](/papers/llm-survey/abstract.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

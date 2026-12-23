---
type: Paper Section
title: "2.2 Technical Evolution of GPT-series Models (part 1 of 6)"
description: "LLM Survey, 2 OVERVIEW › 2.2 Technical Evolution of GPT-series Models (part 1 of 6), p. 7."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["2 OVERVIEW", "2.2 Technical Evolution of GPT-series Models"]
pages: [7, 7]
part: [1, 6]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=7"
    title: "A Survey of Large Language Models, p. 7"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.2 Technical Evolution of GPT-series Models (part 1 of 6)

*A Survey of Large Language Models › 2 OVERVIEW › 2.2 Technical Evolution of GPT-series Models · p. 7*

[p. 7]

Due to the excellent capacity in communicating with humans, ChatGPT has ignited the excitement of the AI community since its release. ChatGPT is developed based on the powerful GPT model with specially optimized conversation capacities. Considering the ever-growing interest in Chat-GPT and GPT models, we add a special discussion about the technical evolution of the GPT-series models, to briefly summarize the progress how they have been developed in the past years. Meanwhile, we drew a schematic diagram depicting the technological evolution of the GPT-series models in Figure 4. The basic principle underlying GPT models is to compress the world knowledge into the decoder-only Transformer model by language modeling, such that it can recover (or memorize) the semantics of world knowledge and serve as a general-purpose task solver. Two key points to the success are (I) training decoder-only Transformer language models that can accurately predict the next word and (II) scaling up the size of language models. Overall, the research of OpenAI on LLMs can be roughly divided into the following stages.

**Early Explorations**. According to one interview with Ilya Sutskever (a co-founder and chief scientist of OpenAI), the idea of approaching intelligent systems with language

The overall viewpoints and summaries are made based on the understanding of the survey authors by reading the papers, blog articles, interview reports and APIs released by OpenAI.

14. [https://hackernoon.com/an-interview-with-ilya-sutskever-co-founder-of-openai](https://hackernoon.com/an-interview-with-ilya-sutskever-co-founder-of-openai)

models was already explored in the early days of OpenAI, while it was attempted with recurrent neural networks (RNN) [121]. With the advent of Transformer, OpenAI developed two initial GPT models, namely GPT-1 [122] and GPT-2 [26], which can be considered as the foundation to more powerful models subsequently i.e., GPT-3 and GPT-4.

• GPT-1. In 2017, the Transformer model [22] was introduced by Google, and the OpenAI team quickly adapted their language modeling work to this new neural network architecture. They released the first GPT model in 2018, i.e., GPT-1 [122], and coined the abbreviation term GPT as the model name, standing for Generative Pre-Training. GPT-1 was developed based on a generative, decoder-only Transformer architecture, and adopted a hybrid approach of unsupervised pre-training and supervised fine-tuning. GPT-1 has set up the core architecture for the GPT-series models and established the underlying principle to model natural language text, i.e., predicting the next word.

• GPT-2. Following a similar architecture of GPT-1, GPT-2 [26] increased the parameter scale to 1.5B, which was trained with a large webpage dataset WebText. As claimed in the paper of GPT-2, it sought to perform tasks via unsupervised language modeling, without explicit fine-tuning using labeled data. To motivate the approach, they introduced a probabilistic form for multi-task solving, i.e., p(output|input, task) (similar approaches have been adopted in [123]), which predicts the output conditioned on the input and task information. To model this conditional probability, language text can be naturally employed as a unified way to format input, output and task information. In this way, the process of solving a task can be cast as a word prediction problem for generating the solution text. Further, they introduced a more formal claim for this idea: “Since the (task-specific) supervised objective is the same as the unsupervised (language modeling) objective but only evaluated on a subset of the sequence, the global minimum of the unsupervised objective is also the global minimum of the supervised objective (for various tasks)” [26]. A basic understanding of this claim is that each (NLP) task can be considered as the word prediction problem based on a subset of the world text. Thus, unsupervised language modeling could be capable in solving various tasks, if it was trained to have sufficient capacity in recovering the world text. These early discussion in GPT-2’s paper echoed in the interview of Ilya Sutskever by Jensen Huang: “What the neural network learns is some representation of the process that produced the text. This text is actually a projection of the world...the more accurate you are in predicting the next word, the higher the fidelity, the more resolution you get in this process...”.

**Capacity Leap**. Although GPT-2 is intended to be an “unsupervised multitask learner”, it overall has an inferior performance compared with supervised fine-tuning stateof-the-art methods. Because it has a relatively small model size, it has been widely fine-tuned in downstream tasks, especially the dialog tasks [124, 125]. Based on GPT-2, GPT-3

words in parentheses.

12. https://openai.com/blog/chatgpt-plugins

13. Note that the discussion of this part can be somewhat subjective.

## Links

- Topic: [GPT-3](/topics/gpt-3.md)
- Topic: [Large language model (LLM)](/topics/large-language-model.md)
- Continues in: [2.2 Technical Evolution of GPT-series Models (part 2)](/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-2.md)
- Parent section: [2 OVERVIEW](/papers/llm-survey/2-overview.md)
- Previous section: [2.1 Background for LLMs](/papers/llm-survey/2-1-background-for-llms-part-5.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

---
type: Paper Section
title: "3.1 Publicly Available Model Checkpoints or APIs (part 2 of 3)"
description: "LLM Survey, 3 RESOURCES OF LLMS › 3.1 Publicly Available Model Checkpoints or APIs (part 2 of 3), p. 12."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["3 RESOURCES OF LLMS", "3.1 Publicly Available Model Checkpoints or APIs"]
pages: [12, 12]
part: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=12"
    title: "A Survey of Large Language Models, p. 12"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.1 Publicly Available Model Checkpoints or APIs (part 2 of 3)

*A Survey of Large Language Models › 3 RESOURCES OF LLMS › 3.1 Publicly Available Model Checkpoints or APIs · p. 12*

[p. 12]

LLaMA
Continue pre-training
Parameter-efficient fine-tuning
Model inheritance
Instruction
Full parameter fine-tuning
tuning
Data inheritance
+ chinese data
+ chat data
Chinese
+ synthetic data
Open-Chinese-LLaMA
Vicuna
Vicuna
+ task data
Panda
Alpaca
Linly-Chinese-LLaMA
Chinese
Yulan-Chat
RLHF
LLaMA
Alpaca
Goat
+ chat data
PKU-Beaver
Lora
BiLLa
Cornucopia
+ synthetic data
+ chat data
+ Alpaca data
Lawyer
LLaMA
OpenFlamingo
LLaVA
BELLE
MiniGPT-4
+ chat data
+ task data
Ziya
QiZhenGPT
Baize
+ task data
Chinese
+ task data
Alpaca
Guanaco
+ task data
+ task data
Chatbridge
Koala
VisionLLM
InstructBLIP
TaoLi
LLaMA
ChatMed
Adapter
PandaGPT
LAWGPT
BenTsao
Multimodal models
Math       Finance
Medicine       Law      Bilingualism      Education

Fig. 5: An evolutionary graph of the research work conducted on LLaMA. Due to the huge number, we cannot include all the LLaMA variants in this figure, even much excellent work. To support incremental update, we share the source file of this figure, and welcome the readers to include the desired models by submitting the pull requests on our GitHub page.

**LLaMA Model Family**. The collection of LLaMA models [57] were introduced by Meta AI in February, 2023, consisting of four sizes (7B, 13B, 30B and 65B). Since released, LLaMA has attracted extensive attention from both research and industry communities. LLaMA models have achieved very excellent performance on various open benchmarks, which have become the most popular open language models thus far. A large number of researchers have extended LLaMA models by either instruction tuning or continual pre-training. In particular, instruction tuning LLaMA has become a major approach to developing customized or specialized models, due to the relatively low computational costs. To effectively adapt LLaMA models in non-English languages, it often needs to extend the original vocabulary (trained mainly on English corpus) or fine-tune it with instructions or data in the target language. Among these extended models, Stanford Alpaca [146] is the first open instruct-following model fine-tuned based on LLaMA (7B). It is trained by 52K instruction-following demonstrations generated via self-instruct [147] using text-davinci-003. The instruction data, named Alpaca-52K, and training code have been extensively adopted in subsequent work, such as Alpaca-LoRA [148] (a reproduction of Stanford Alpaca using LoRA [149]), Koala [150], and BELLE [151]. In addition, Vicuna [152] is another popular LLaMA variant, trained upon user-shared conversations collected from ShareGPT [153].

Due to the excellent performance and availability of the LLaMA model family, many multimodal models incorporate them as the base language models, to achieve strong language understanding and generation abilities. Compared with other variants, Vicuna is more preferred in multimodal language models, which have led to the emergence of a variety of popular models, including LLaVA [154], MiniGPT-4 [155], InstructBLIP [156], and PandaGPT [157]. The release of LLaMA has greatly advanced the research progress of LLMs. To summarize the research work conducted on LLaMA, we present a brief evolutionary graph in Figure 5.

**Public API of LLMs**. Instead of directly using the model copies, APIs provide a more convenient way for common users to use LLMs, without the need of running the model locally. As a representative interface for using LLMs, the APIs for the GPT-series models [46, 55, 66, 105] have been widely used for both academia and industry. OpenAI has provided seven major interfaces to the models in GPT-3 series: ada, babbage, curie, davinci (the most powerful version in GPT-3 series), text-ada-001, text-babbage-001, and text-curie-001. Among them, the first four interfaces can be further finetuned on the host server of OpenAI. In particular, babbage, curie, and davinci correspond to the GPT-3 (1B), GPT-3 (6.7B), and GPT-3 (175B) models,

19. https://platform.openai.com/docs/api-reference/introduction

## Links

- Topic: [Adaptation and fine-tuning](/topics/adaptation-and-fine-tuning.md)
- Topic: [LLaMA](/topics/llama.md)
- Previous part: [3.1 Publicly Available Model Checkpoints or APIs (part 1)](/papers/llm-survey/3-1-publicly-available-model-checkpoints-or-apis-part-1.md)
- Continues in: [3.1 Publicly Available Model Checkpoints or APIs (part 3)](/papers/llm-survey/3-1-publicly-available-model-checkpoints-or-apis-part-3.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

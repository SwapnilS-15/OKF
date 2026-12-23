---
type: Paper Section
title: "4.2.4 Decoding Strategy (part 2 of 2)"
description: "LLM Survey, 4 PRE-TRAINING › 4.2 Architecture › 4.2.4 Decoding Strategy (part 2 of 2), p. 27."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["4 PRE-TRAINING", "4.2 Architecture", "4.2.4 Decoding Strategy"]
pages: [27, 27]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=27"
    title: "A Survey of Large Language Models, p. 27"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.2.4 Decoding Strategy (part 2 of 2)

*A Survey of Large Language Models › 4 PRE-TRAINING › 4.2 Architecture › 4.2.4 Decoding Strategy · p. 27*

[p. 27]

Recently, researchers have also explored other sampling strategies for LLMs. For instance, η-sampling [313] further improves top-p sampling by introducing a dynamic threshold based on the probability distribution. Furthermore, contrastive search [314] and typical sampling [315] can be utilized to improve the generation coherence during decoding. Since it has been found that large models tend to assign higher probability to important tokens compared to small models, contrastive decoding [316] utilizes a larger LM (e.g., OPT-13B) and a smaller LM (e.g., OPT-125M) to measure their log-likelihood differences. Subsequently, tokens are sampled based on the delta value of the probability distribution, thereby amplifying the impact of important tokens. Based on this contrastive idea, DoLa [317] further extends this approach to contrasting the logits across different layers of a single LLM, as higher layers tend to assign more weight to important tokens.

**Practical Settings.** In practice, existing libraries (e.g., Transformers [201]) and public APIs of LLMs (e.g., OpenAI) have supported various decoding strategies to serve different scenarios of text generation. Next, we present the decoding settings of several representative LLMs:

• T5 [82] utilizes greedy search as the default setting and applies beam search (beam size of 4) with a length penalty of 0.6 for translation and summarization tasks.

• GPT-3 [55] employs beam search with a beam size of 4 and a length penalty of 0.6 for all generation tasks.

• Alpaca [146] utilizes sampling-based strategies with top-k (k = 50), top-p (p = 0.9), and temperature of 0.7 for open-ended generation.

• LLaMA [57] applies diverse decoding strategies tailored to specific tasks. For instance, it employs the greedy search for question answering tasks while utilizes a sampling strategy with the temperature settings of 0.1 (pass@1) and 0.8 (pass@100) for code generation.

• OpenAI API supports several basic decoding strategies, including greedy search (by setting temperature to 0), beam search (with the setting best\_of), temperature sampling (with the setting temperature), nucleus sampling (with the setting top\_p). It also introduce parameters presence\_penalty and frequency\_penalty to control the repetition degree of generation. According to the OpenAI’s document, their APIs would produce different outputs even if the input and the hyper-parameters are the same. Setting temperature to 0 can yield more deterministic outputs, albeit with a slight chance of variability.

## Links

- Previous part: [4.2.4 Decoding Strategy (part 1)](/papers/llm-survey/4-2-4-decoding-strategy-part-1.md)
- Next section: [4.2.5 Summary and Discussion](/papers/llm-survey/4-2-5-summary-and-discussion.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

---
type: Paper Section
title: "4.2.4 Decoding Strategy (part 1 of 2)"
description: "LLM Survey, 4 PRE-TRAINING › 4.2 Architecture › 4.2.4 Decoding Strategy (part 1 of 2), pp. 26–27."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["4 PRE-TRAINING", "4.2 Architecture", "4.2.4 Decoding Strategy"]
pages: [26, 27]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=26"
    title: "A Survey of Large Language Models, pp. 26–27"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.2.4 Decoding Strategy (part 1 of 2)

*A Survey of Large Language Models › 4 PRE-TRAINING › 4.2 Architecture › 4.2.4 Decoding Strategy · pp. 26–27*

[p. 26]

After the LLMs have been pre-trained, it is essential to employ a specific decoding strategy to generate the appropriate output from the LLMs.

**Background.** We start the discussion with the prevalent decoder-only architecture, and introduce the auto-regressive decoding mechanism. Since such LLMs are pre-trained based on the language modeling task (Equation 6), a basic decoding method is greedy search that predicts the most likely token at each step based on the previously generated tokens, formally modeled as:

where xi is the token with the highest probability at ith step of generation conditioned on the context <i. For instance in Figure 10, when predicting the next token of the sentence “I am sleepy. I start a pot of”, greedy search selects the token “coffee” which has the highest probability at the current step. Greedy search can achieve satisfactory results in text generation tasks (e.g., machine translation and text summarization), in which the output is highly dependent on the input [305]. However, in terms of open-ended generation tasks (e.g., story generation and dialog), greedy search sometimes tends to generate awkward and repetitive sentences [306].

As another alternative decoding strategy, samplingbased methods are proposed to randomly select the next token based on the probability distribution to enhance the randomness and diversity during generation:

For the example in Figure 10, sampling-based methods will sample the word “coffee” with higher probability while

[p. 27]

also retaining the possibilities of selecting the rest words, “water”, “tea”, “rice”, etc.

Not limited to the decoder-only architecture, these two decoding methods can be generally applied to encoderdecoder models and prefix decoder models in a similar way.

**Improvement for Greedy Search.** Selecting the token with the highest probability at each step may result in overlooking a sentence with a higher overall probability but a lower local estimation. Next, we introduce several improvement strategies to alleviate this issue.

• Beam search. Beam search [307] retains the sentences with the n (beam size) highest probabilities at each step during the decoding process, and finally selects the generated response with the top probability. Typically, the beam size is configured within the range of 3 to 6. However, opting for a larger beam size might result in a decline in performance [308].

• Length penalty. Since beam search favours shorter sentences, imposing length penalty (a.k.a., length normalization) is a commonly used technique [309] to overcome this issue, which normalizes the sentence probability according to the sentence length (divided by an exponential power α of the length).

Besides, some researchers [310] propose to penalize the generation of previously generated tokens or n-grams to alleviate the issue of repetitive generation. In addition, diverse beam search [311] can be leveraged to produce a set of diverse outputs based on the same input.

**Improvement for Random Sampling.** Sampling-based methods sample the token over the whole vocabulary, which may select wrong or irrelevant tokens (e.g., “happy” and “Boh” in Figure 10) based on the context. To improve the generation quality, several strategies have been proposed for mitigating or preventing the selection of words with exceedingly low probabilities.

• Temperature sampling. To modulate the randomness of sampling, a practical method is to adjust the temperature coefficient of the softmax function for computing the probability of the j-th token over the vocabulary:

where lj′ is the logits of each word and t is the temperature coefficient. Reducing the temperature t increases the chance of selecting words with high probabilities while decreases the chances of selecting words with low probabilities. When t is set to 1, it becomes the default random sampling; when t is approaching 0, it is equivalent to greedy search. In addition, when t goes to infinity, it degenerates to uniform sampling.

• Top-k sampling. Different from temperature sampling, top-k sampling directly truncates the tokens with lower probability and only samples from the tokens with the top k highest probabilities [312]. For example in Figure 10, top-5 sampling will sample from the words “coffee”, “water”, “tea”, “rice”, and “chai” from their re-scaled probabilities.

• Top-p sampling. Since top-k sampling does not consider the overall possibility distribution, a constant value of k may be not be suitable for different contexts. Therefore, top-p sampling (a.k.a., nucleus sampling) is proposed by sampling

from the smallest set having a cumulative probability above (or equal to) p [306]. In practice, the smallest set can be constructed by gradually adding tokens from the vocabulary sorted in descending order of generative probability, until their cumulative value exceeds p.

## Links

- Topic: [Transformer architecture](/topics/transformer.md)
- Continues in: [4.2.4 Decoding Strategy (part 2)](/papers/llm-survey/4-2-4-decoding-strategy-part-2.md)
- Parent section: [4.2 Architecture](/papers/llm-survey/4-2-architecture.md)
- Previous section: [4.2.3 Pre-training Tasks](/papers/llm-survey/4-2-3-pre-training-tasks.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

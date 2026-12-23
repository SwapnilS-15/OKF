---
type: Paper Section
title: "10.2 On the path to more general artificial intelligence (part 2 of 2)"
description: "Sparks of AGI, 10 Directions and Conclusions › 10.2 On the path to more general artificial intelligence (part 2 of 2), p. 94."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["10 Directions and Conclusions", "10.2 On the path to more general artificial intelligence"]
pages: [94, 94]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=94"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, p. 94"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 10.2 On the path to more general artificial intelligence (part 2 of 2)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 10 Directions and Conclusions › 10.2 On the path to more general artificial intelligence · p. 94*

[p. 94]

• Cognitive fallacies and irrationality: The model seems to exhibit some of the limitations of human knowledge and reasoning, such as cognitive biases and irrationality (such as biases of confirmation, anchoring, and base-rate neglect) and statistical fallacies. The model may inherit some of the biases, prejudices, or errors that are present in its training data, which may reflect the distribution of opinions or perspectives linked to subsets of the population or larger common views and assessments.

• Challenges with sensitivity to inputs: The model’s responses can be very sensitive to details of the framing or wording of prompts and their sequencing in a session. Such non-robustness suggests that significant effort and experimentation is often required with engineering prompts and their sequencing and that uses in the absence of such investments of time and effort by people can lead to suboptimal and non-aligned inferences and results.

A limitation of our exploration is the absence of a clear distinction between drawbacks founded in the way that the reinforcement learning step (RLHF) was carried out, versus drawbacks which are fundamentally inherent in the larger architecture and methodology. For example, it is not clear to what extent the hallucination problem can be addressed via a refined reinforcement learning step or via a focused effort to introduce new forms of calibration about the likelihoods of the veracity of alternative inferences that the system can compute and consider in its generations (see also [Ope23] for more discussion on this). To draw an analogy to humans, cognitive biases and irrational thinking may be based in artifacts of our culture as well as to limitations in our cognitive capabilities. Pursuing better understandings of the sources and potential solutions to challenges of hallucination in GPT-4, will benefit from studies that compare several versions of the RL stage over the same architecture.

A broader question on the identified limitations is: which of the aforementioned drawbacks can be mitigated within the scope of next word prediction? Is it simply the case that a bigger model and more data will fix those issues, or does the architecture need to be modified, extended, or reformulated? Potential extensions to next word prediction include the following:

• External calls by the model to components and tools such as a calculator, a database search or code execution, as suggested in Section 5.1.

• A richer, more complex “slow-thinking” deeper mechanism that oversees the “fast-thinking” mechanism of next word prediction. Such an approach could allow the model to perform long-term planning, exploration, or verification, and to maintain a working memory or a plan of action. The slow-thinking mechanism would use the next word prediction model as a subroutine, but it would also have access to external sources of information or feedback, and it would be able to revise or correct the outputs of the fast-thinking mechanism.

• Integration of long-term memory as an inherent part of the architecture, perhaps in the sense that both the input and output of the model will include, in addition to the tokens representing the text, a vector which represents the context.

• Going beyond single-word prediction: Replacing the sequence of tokens by a hierarchical structure, where higher-level parts of the text such as sentences, paragraphs or ideas are represented in the embedding and where the content is generated in a top-down manner. It is unclear whether richer predictions about the sequencing and interdependency of such higher-level concepts might emerge from large-scale compute and data centered on a next-word–prediction paradigm.

## Links

- Topic: [Planning limitations of autoregressive models](/topics/planning-limitations-of-autoregressive-models.md)
- Topic: [Robustness](/topics/robustness.md)
- Topic: [Tool use and LLM agents](/topics/tool-use.md)
- Previous part: [10.2 On the path to more general artificial intelligence (part 1)](/papers/sparks-of-agi/10-2-on-the-path-to-more-general-artificial-intelligenc-part-1.md)
- Next section: [10.3 What is actually happening?](/papers/sparks-of-agi/10-3-what-is-actually-happening.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

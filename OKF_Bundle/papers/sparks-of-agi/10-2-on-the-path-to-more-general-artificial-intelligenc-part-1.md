---
type: Paper Section
title: "10.2 On the path to more general artificial intelligence (part 1 of 2)"
description: "Sparks of AGI, 10 Directions and Conclusions › 10.2 On the path to more general artificial intelligence (part 1 of 2), p. 93."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["10 Directions and Conclusions", "10.2 On the path to more general artificial intelligence"]
pages: [93, 93]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=93"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, p. 93"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 10.2 On the path to more general artificial intelligence (part 1 of 2)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 10 Directions and Conclusions › 10.2 On the path to more general artificial intelligence · p. 93*

[p. 93]

Some of the areas where GPT-4 (and LLMs more generally) should be improved to achieve more general intelligence include (note that many of them are interconnected):

• Confidence calibration: The model has trouble knowing when it should be confident and when it is just guessing. It both makes up facts that have not appeared in its training data, and also exhibits inconsistencies between the generated content and the prompt, which we referred to as open-domain and closed-domain hallucination in Figure 1.8. These hallucinations can be stated in a confident and persuasive manner that can be difficult to detect. Thus, such generations can lead to errors, and also to confusion and mistrust. While hallucination is a good thing when generating creative content, reliance on factual claims made by a model with hallucinations can be costly, especially for uses in high-stakes domains such as healthcare. There are several complementary ways to attempt to address hallucinations. One way is to improve the calibration of the model (either via prompting or fine-tuning) so that it either abstains from answering when it is unlikely to be correct or provides some other indicator of confidence that can be used downstream. Another approach, that is suitable for mitigating open-domain hallucination, is to insert information that the model lacks into the prompt, for example by allowing the model to make calls to external sources of information, such as a search engine as in Section 5.1. For closed-domain hallucination the use of additional model computation through post-hoc checks is also promising, see Figure 1.8 for an example. Finally, building the user experience of an application with the possibility of hallucinations in mind can also be part of an effective mitigation strategy.

• Long-term memory: The model’s context is very limited, it operates in a “stateless” fashion and there is no obvious way to teach the model new facts. In fact, it is not even clear whether the model is able to perform tasks which require an evolving memory and context, such as reading a book, with the task of following the plot and understanding references to prior chapters over the course of reading.

• Continual learning: The model lacks the ability to update itself or adapt to a changing environment. The model is fixed once it is trained, and there is no mechanism for incorporating new information or feedback from the user or the world. One can fine-tune the model on new data, but this can cause degradation of performance or overfitting. Given the potential lag between cycles of training, the system will often be out of date when it comes to events, information, and knowledge that came into being after the latest cycle of training.

• Personalization: Some of the applications require the model to be tailored to a specific organization or end user. The system may need to acquire knowledge about the workings of an organization or the preferences of an individual. And in many cases, the system would need to adapt in a personalized manner over periods of time with specific changes linked to the dynamics of people and organizations. For example, in an educational setting, there would be an expectation of the need for the system to understand particular learning styles as well as to adapt over time to a student’s progress with comprehension and prowess. The model does not have any way to incorporate such personalized information into its responses, except by using meta-prompts, which are both limited and inefficient.

• Planning and conceptual leaps: As suggested by the examples in Section 8, the model exhibits difficulties in performing tasks that require planning ahead or that require a “Eureka idea” constituting a discontinuous conceptual leap in the progress towards completing a task. In other words, the model does not perform well on tasks that require the sort of conceptual leaps of the form that often typifies human genius.

• Transparency, interpretability and consistency: Not only does the model hallucinate, make up facts and produce inconsistent content, but it seems that the model has no way of verifying whether or not the content that it produces is consistent with the training data, or whether it’s self-consistent. While the model is often able to provide high-quality post-hoc explanations for its decisions (as demonstrated in Section 6.2), using explanations to verify the process that led to a certain decision or conclusion only works when that process is accurately modeled and a sufficiently powerful explanation process is also accurately modeled (Section 6.2). Both of these conditions are hard to verify, and when they fail there are inconsistencies between the model’s decisions and its explanations. Since the model does not have a clear sense of its own limitations it makes it hard to establish trust or collaboration with the user without extensive experimentation in a narrow domain.

## Links

- Topic: [Artificial general intelligence (AGI)](/topics/artificial-general-intelligence.md)
- Topic: [Calibration](/topics/calibration.md)
- Topic: [Explainability and interpretability](/topics/explainability-and-interpretability.md)
- Topic: [Hallucination](/topics/hallucination.md)
- Continues in: [10.2 On the path to more general artificial intelligence (part 2)](/papers/sparks-of-agi/10-2-on-the-path-to-more-general-artificial-intelligenc-part-2.md)
- Parent section: [10 Directions and Conclusions](/papers/sparks-of-agi/10-directions-and-conclusions.md)
- Previous section: [10.1 Definitions of intelligence, AI, and AGI](/papers/sparks-of-agi/10-1-definitions-of-intelligence-ai-and-agi.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

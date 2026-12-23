---
type: Paper Section
title: "1.1 Our approach to studying GPT-4’s intelligence (part 1 of 2)"
description: "Sparks of AGI, 1 Introduction › 1.1 Our approach to studying GPT-4’s intelligence (part 1 of 2), pp. 6–8."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["1 Introduction", "1.1 Our approach to studying GPT-4’s intelligence"]
pages: [6, 8]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=6"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 6–8"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 1.1 Our approach to studying GPT-4’s intelligence (part 1 of 2)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 1 Introduction › 1.1 Our approach to studying GPT-4’s intelligence · pp. 6–8*

[p. 6]

How can we measure the intelligence of an LLM that has been trained on an unknown but extremely vast corpus of web-text data? The standard approach in machine learning is to evaluate the system on a set of standard benchmark datasets, ensuring that they are independent of the training data and that they cover a range of tasks and domains. This approach is designed to separate true learning from mere memorization, and

Note that the improving we refer to here is a slow type of learning, which eventually comes to a halt, as opposed to the fast-paced and real-time learning one would expect from an AGI.

[p. 7]

Figure 1.3: We queried GPT-4 three times, at roughly equal time intervals over the span of a month while the system was being refined, with the prompt “Draw a unicorn in TikZ”. We can see a clear evolution in the sophistication of GPT-4’s drawings.

is backed up by a rich theoretical framework [SSBD14, MRT18]. However, this methodology is not necessarily suitable for studying GPT-4, for two reasons. First, since we do not have access to the full details of its vast training data, we have to assume that it has potentially seen every existing benchmark, or at least some similar data. For example, it seems like GPT-4 knows the recently proposed BIG-bench [SRR+22] (at least GPT-4 knows the canary GUID from BIG-bench). Of course, OpenAI themselves have access to all the training details, and thus their report [Ope23] contains a lot of detailed benchmark results. Nevertheless, the second reason for going beyond traditional benchmarks is probably more significant: One of the key aspects of GPT-4’s intelligence is its generality, the ability to seemingly understand and connect any topic, and to perform tasks that go beyond the typical scope of narrow AI systems. Some of GPT-4’s most impressive performance are on tasks that do not admit a single solution, such as writing a graphic user interface (GUI) or helping a human brainstorm on some work-related problem. Benchmarks for such generative or interactive tasks can be designed too, but the metric of evaluation becomes a challenge (see e.g., [PSZ+21] for some recent progress on this active research area in NLP). We note that criticisms of the standard approach to measure AI systems were also made in [Cho19], where a new benchmark was proposed to evaluate general intelligence. We do not test GPT-4 on the latter benchmark for the reasons previously mentioned, as well as the fact that the benchmark is visual in nature and thus more appropriate for the multimodal version of GPT-4 described in [Ope23].

To overcome the limitations described above, we propose here a different approach to studying GPT-4 which is closer to traditional psychology rather than machine learning, leveraging human creativity and curiosity. We aim to generate novel and difficult tasks and questions that convincingly demonstrate that GPT-4 goes far beyond memorization, and that it has a deep and flexible understanding of concepts, skills, and domains (a somewhat similar approach was also proposed in [CWF+22]). We also aim to probe GPT-4’s responses and behaviors, to verify its consistency, coherence, and correctness, and to uncover its limitations and biases. We acknowledge that this approach is somewhat subjective and informal, and that it may not satisfy the rigorous standards of scientific evaluation. However, we believe that it is a useful and necessary first step to appreciate the remarkable capabilities and challenges of GPT-4, and that such a first step opens up new opportunities for developing more formal and comprehensive methods for testing and analyzing AI systems with more general intelligence.

To illustrate our approach to assessing GPT-4’s intelligence, let us consider the first two example interactions with GPT-4 that we have in Figure 1.1. The first example is asking GPT-4 to write a proof of the infinitude of primes in the form of a poem. This is a challenging task that requires combining elementary mathematical reasoning, poetic expression, and natural language generation. The second example is asking GPT-4 to draw a unicorn in TiKZ. This is another challenging task that requires combining visual imagination and coding skills. In both cases, GPT-4 produces impressive outputs that are far superior to those of ChatGPT, a previous state-of-the-art LLM, and at least comparable (if not superior) to what a human would do.

[p. 8]

Figure 1.4: We gave to GPT-4 a transformed version of the TikZ code it produced for Figure 1.1, with the part drawing the horn removed. We asked for code to add back the horn, and display the result. This demonstrates that GPT-4 can “see” despite being a pure language model (we emphasize again that the version we test with is not multimodal).

## Links

- Topic: [BIG-bench](/topics/big-bench.md)
- Topic: [Data contamination](/topics/data-contamination.md)
- Topic: [Simulated professional and academic exams](/topics/simulated-exams.md)
- Continues in: [1.1 Our approach to studying GPT-4’s intelligence (part 2)](/papers/sparks-of-agi/1-1-our-approach-to-studying-gpt-4s-intelligence-part-2.md)
- Parent section: [1 Introduction](/papers/sparks-of-agi/1-introduction-part-1.md)
- Previous section: [1 Introduction](/papers/sparks-of-agi/1-introduction-part-3.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

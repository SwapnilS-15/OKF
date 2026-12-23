---
type: Paper Section
title: "1.2 Social impact and the foundation models ecosystem (part 1 of 2)"
description: "Foundation Models report, 1 INTRODUCTION › 1.2 Social impact and the foundation models ecosystem (part 1 of 2), pp. 7–9."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["1 INTRODUCTION", "1.2 Social impact and the foundation models ecosystem"]
pages: [7, 9]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=7"
    title: "On the Opportunities and Risks of Foundation Models, pp. 7–9"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 1.2 Social impact and the foundation models ecosystem (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 1 INTRODUCTION › 1.2 Social impact and the foundation models ecosystem · pp. 7–9*

[p. 7]

Foundation models are scientifically interesting due to their impressive performance and capabilities, but what makes them critical to study is the fact that they are quickly being integrated into realworld deployments of AI systems with far-reaching consequences on people. For example, Google search, which boasts 4 billion users, now depends on foundation models like BERT [Devlin et al. 2019] as one of its signals.

https://blog.google/products/search/search-language-understanding-bert/

[p. 8]

We must thus pause and ask: What is the nature of this social impact? In this report, we address many aspects of this question: the potential exacerbation of social inequities (§5.1: fairness), the economic impact due to increased capabilities (§5.5: economics), the environmental impact due to increased computation demands (§5.3: environment), potential concerns of amplifying disinformation (§5.2: misuse), legal ramifications due to powerful generative capabilities (§5.4: legality), ethical issues resulting from homogenization, and the broader political economy in which foundation models are developed and deployed (§5.6: ethics). Given the protean nature of foundation models and their unmapped capabilities, how can we responsibly anticipate and address the ethical and societal considerations they raise? A recurring theme is that it is easier to reason about the social impact of specific systems deployed to specific users than it is to reason about the social impact of foundation models, which could be adapted to any number of unforeseen downstream systems.

Before attempting to answer these questions, we need to lay some groundwork. First, let us distinguish between research on foundation models and deployment of foundation models. Most of what is publicly known is foundation models research — through academic papers, demonstrations, and progress on leaderboards. While the production of knowledge can play a vital role in shaping the future, the direct social impact is through the actual deployment of these models, which is governed by proprietary practices on often private data. Sometimes the deployment is through new products — e.g., GitHub’s Copilot based on OpenAI’s Codex model [Chen et al. 2021f], but often, it is through upgrades to existing products (e.g., Google search using BERT). Research models are often not extensively tested and might have unknown failure modes; warning labels should be placed on research models that are not fit to deploy. On the other hand, deployed foundation models that actually affect people’s lives should be subject to much more rigorous testing and auditing.

To further understand the research and deployment of foundation models, we must zoom out and consider the full ecosystem that these foundation models inhabit, from data creation to actual deployment. It is important to note that the foundation model is only one component (though an increasingly important component) of an AI system. Simplifying, we can think about the ecosystem of a foundation model in terms of sequence of stages, extending the training and adaptation stages from before. Appropriately, as we’re interested in social impact, people occupy both ends of the pipeline. This ecosystem view allows us to see that different questions about foundation models (e.g., whether a foundation model is ethical) should actually be answered with respect to different stages.

(1) **Data creation**: Data creation is fundamentally a human-centric process: all data is created by people and most data is at least implicitly about people. Sometimes data is created by people for other people in the form of emails, articles, photos, etc., and sometimes it is a measurement of people (e.g., genomic data) or a measurement of the environment people live in (e.g., satellite images). It is important to note that all data has an owner and is created with a purpose (where that purpose may or may not include training a foundation model).

(2) **Data curation**: Data is then curated into datasets. There is no single natural distribution of data; even the most permissive Internet crawl requires some selection and post-filtering.

Ensuring data relevance and quality while respecting legal and ethical constraints is critical but challenging. While this is recognized in industry, it is underappreciated in AI research (§4.6: data).

https://copilot.github.com/

In practice, the end of the pipeline is followed by monitoring, and feedback is used to readjust the previous stages.

[p. 9]

(3) **Training**: Training foundation models on these curated datasets is the celebrated centerpiece in AI research, though it is only one of many stages.

(4) **Adaptation**: In the context of machine learning research, adaptation is about creating a new model based on the foundation model that performs some task (e.g., document summarization).

## Links

- Topic: [Foundation model](/topics/foundation-model.md)
- Continues in: [1.2 Social impact and the foundation models ecosystem (part 2)](/papers/foundation-models/1-2-social-impact-and-the-foundation-models-ecosystem-part-2.md)
- Parent section: [1 INTRODUCTION](/papers/foundation-models/1-introduction.md)
- Previous section: [1.1.1 Naming.](/papers/foundation-models/1-1-1-naming.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)

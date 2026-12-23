---
type: Paper Section
title: "1.3 The future of foundation models (part 2 of 3)"
description: "Foundation Models report, 1 INTRODUCTION › 1.3 The future of foundation models (part 2 of 3), pp. 11–12."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["1 INTRODUCTION", "1.3 The future of foundation models"]
pages: [11, 12]
part: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=11"
    title: "On the Opportunities and Risks of Foundation Models, pp. 11–12"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 1.3 The future of foundation models (part 2 of 3)

*On the Opportunities and Risks of Foundation Models › 1 INTRODUCTION › 1.3 The future of foundation models · pp. 11–12*

[p. 11]

to publicly release code and datasets, and packages such as TensorFlow [Abadi et al. 2016] and PyTorch [Paszke et al. 2019] made it much easier for people to collaborate and build off of each other’s work. Initiatives like the ML Reproducibility Challenge as well as reproducibility checklists adopted by major conferences [Pineau et al. 2020], alongside platforms like CodaLab Worksheets helped advance community standards for reproducibility. This resulted in a surge in technological innovation and progress.

Foundation models start to roll back this positive trend. Some models (e.g., GPT-3) are not released at all (only API access to a limited pool of people). Even datasets (e.g., for GPT-2) are not released. While trained models may be available (e.g., BERT), the actual training of foundation models is unavailable to the vast majority of AI researchers, due to the much higher computational cost and the complex engineering requirements.

Some meaningful research can still be done by training smaller models within reach of an academic budget, and indeed the surprisingly regularity predicted by scaling laws [Kaplan et al. 2020] make this a viable strategy for cases where the differences due to scale are quantitative (e.g., accuracy goes up). However, due to the emergent nature of these foundation models, some functionalities like in-context learning have only been demonstrated in models of sufficient size, so scale is needed to even ask the right questions.

It is also possible to productively study pre-existing models that have been released; indeed, this has led to a large subcommunity within NLP for probing these models [Rogers et al. 2020; Manning et al. 2020]. Having access to existing models can be useful for powering downstream applications or identifying defects (e.g., bias), but this might not be enough for us to design better architectures or training objectives for foundation models that can fix these defects (e.g., mitigate the bias). It is worth reflecting on how much of NLP research today is based on BERT, a particular (and somewhat arbitrary) foundation model. Given the need to infuse social awareness and ethical design into the construction of these models, it is possible that we need to build foundation models that look quite different from what exists today. This will demand intense experimentation at scale.

Community efforts such as EleutherAI and Hugging Face’s BigScience project are attempting to train large foundation models, but the gap between the private models that industry can train and the ones that are open to the community will likely remain large if not grow. Further, today startups (OpenAI, Anthropic, AI21 Labs, etc.) are much more well-resourced than academia and can therefore still afford to train the largest foundation models (e.g., OpenAI’s GPT-3). However, big tech companies are on a completely different level in terms of resources, especially in terms of the infrastructure, users, and data that come from their market position. The fundamental centralizing nature of foundation models means that the barrier to entry for developing them will continue to rise, so that even startups, despite their agility, will find it difficult to compete, a trend that is reflected in the development of search engines [Radinsky 2015].

One way to close the resource gap is for the government to invest in public infrastructure. We can look to Big Science projects such as the Hubble Space Telescope and the Large Hadron Collider as inspiration, where substantial investment made possible fundamental scientific discoveries which wouldn’t have been possible. One can imagine a similar infrastructure for computing, from which academic research on foundation models would greatly benefit. In the US, the nascent National Research Cloud initiative is a step in this direction.

10https://paperswithcode.com/rc2020

11https://worksheets.codalab.org/

12https://www.eleuther.ai/

14https://hai.stanford.edu/policy/national-research-cloud

13https://bigscience.huggingface.co/

[p. 12]

Another complementary approach is to rely on volunteer computing, in which any of the billions of computing devices (nodes) can connect to a central server and contribute computation. The Folding@home project has successfully implemented this approach for simulating protein dynamics [Beberg et al. 2009]. Recently, the Learning@home project is attempting to harness volunteer computing for training foundation models [Ryabinin and Gusev 2020]. The high latency connections between nodes and the high bandwidth requirements for training foundation models make this an open technical challenge.

## Links

- Previous part: [1.3 The future of foundation models (part 1)](/papers/foundation-models/1-3-the-future-of-foundation-models-part-1.md)
- Continues in: [1.3 The future of foundation models (part 3)](/papers/foundation-models/1-3-the-future-of-foundation-models-part-3.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)

---
type: Paper Section
title: "4.11 Interpretability"
description: "Foundation Models report, 4 TECHNOLOGY › 4.11 Interpretability, pp. 123–124."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.11 Interpretability"]
pages: [123, 124]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=123"
    title: "On the Opportunities and Risks of Foundation Models, pp. 123–124"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.11 Interpretability

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.11 Interpretability · pp. 123–124*

[p. 123]

Authors: John Hewitt\*, Armin W. Thomas\*, Pratyusha Kalluri, Rodrigo Castellon, Christopher D. Manning

Compared to most other machine learning models, foundation models are characterized by a vast increase in training data and complexity and the emergence of unforeseen capabilities: foundation models are able to do unforeseen tasks and do these tasks in unforeseen ways. The increasing adoption of foundation models thereby creates growing desires, demands, and unprecedented challenges for understanding their behavior.

In contrast to task-specific models, foundation models are trained across vast and usually highly disparate datasets, potentially spanning many domains and modalities (see §4.2: training). Through this training, foundation models learn an exceptionally wide range of behaviors, which can vary profoundly between tasks and domains, as demonstrated by their ability to be adapted to different types of downstream tasks and to exhibit behaviors that are specific for each of these tasks (see §4.3: adaptation). Take GPT-3 as an example, which was trained as one huge model to simply predict the next word in a text. While this is a very specific and simple-to-define learning task, it has enabled GPT-3 to gain capabilities that far exceed those that one would associate with next word prediction, by combining it with a vast training dataset that comprises all kinds of internet text. As a result, GPT-3 can now adapt behaviors that are clearly outside of the scope of its original training task, such as simple arithmetic and computer programming, when provided with a few training samples. This demonstrates that it is challenging to answer even the seemingly simplest question about a foundation model: what capabilities does it have?

Moreover, it is an open question to what extent these diverse capabilities rely on distinct or shared model mechanisms, akin to algorithmic building blocks within the model. On the one hand, foundation models can be interpreted as single models, which utilize some set of generalizable model mechanisms to perform well across tasks and domains. In this case, a full understanding of their behavior can be gained by identifying and characterising these mechanisms. On the other hand, the ability of foundation models to adapt profoundly distinct behaviors for different tasks suggests that they can also be understood as a large collection of independent expert models, each tailored to a specific task. For example, it seems unlikely that the model parameters that GPT-3 uses to do arithmetic could have much to do with the parameters used to translate from English to French. In this case, explanations of model behavior in one task are therefore not necessarily informative about behavior in other tasks. We refer to this as the one model–many model nature of foundation models (see Figure 23) and argue that understanding where foundation models lie on this spectrum between one and many models will be central to understanding their behavior.

Toward systematizing this area of study, we present and discuss three levels of understanding foundation models [inspired by Marr 1982]: we first discuss the challenges and opportunities in understanding what a model is capable of doing, then why it outputs certain behaviors, and lastly how it does it. Specifically, questions of what aim to characterize the kinds of behaviors that a model can perform without peeking inside the model, while questions of why aim to provide explanations of the model’s behaviors in terms of potential causes in the data, and questions of how aim to understand the internal model representations and mechanisms that produce these behaviors. After presenting all three levels, we conclude by discussing potential consequences resulting from the non-interpretability and interpretability of foundation models.

[p. 124]

Fig. 23. The one model–many model nature of foundation models: A central interpretability question is to understand where a foundation model lies on the spectrum between one model and many models. As one model, behavior can be made interpretable by identifying and characterising the finite number of generalizable model mechanisms used to produce behaviors across tasks (e.g., mechanisms that assign meaning to words, compare quantities, and perform arithmetic). As many models, explanations of model behavior in one task are not necessarily informative about behavior in other tasks, thus requiring the independent study of behavior in each task.

## Links

- Topic: [Explainability and interpretability](/topics/explainability-and-interpretability.md)
- Parent section: [4 TECHNOLOGY](/papers/foundation-models/4-technology.md)
- Subsection: [4.11.1 Characterizing behavior.](/papers/foundation-models/4-11-1-characterizing-behavior-part-1.md)
- Subsection: [4.11.2 Explaining behavior.](/papers/foundation-models/4-11-2-explaining-behavior.md)
- Subsection: [4.11.3 Characterizing model mechanisms.](/papers/foundation-models/4-11-3-characterizing-model-mechanisms-part-1.md)
- Subsection: [4.11.4 Impacts of non-interpretability and interpretability.](/papers/foundation-models/4-11-4-impacts-of-non-interpretability-and-interpretabi.md)
- Previous section: [4.10.4 Challenge: appropriate data assumptions and mathematical tools.](/papers/foundation-models/4-10-4-challenge-appropriate-data-assumptions-and-mathe.md)
- Next section: [4.11.1 Characterizing behavior.](/papers/foundation-models/4-11-1-characterizing-behavior-part-1.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)

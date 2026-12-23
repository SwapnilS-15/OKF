---
type: Paper Section
title: "4.5.4 Productionization of foundation models."
description: "Foundation Models report, 4 TECHNOLOGY › 4.5 Systems › 4.5.4 Productionization of foundation models., p. 100."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.5 Systems", "4.5.4 Productionization of foundation models."]
pages: [100, 100]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=100"
    title: "On the Opportunities and Risks of Foundation Models, p. 100"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.5.4 Productionization of foundation models.

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.5 Systems › 4.5.4 Productionization of foundation models. · p. 100*

[p. 100]

As the community continues to push the capabilities of foundation models, realizing their potential will require addressing the challenges associated with deploying these resource-intensive models in production. These challenges include performing model inference with tight latency targets, and ensuring that models and data are monitored in an automated way.

For applications with strict cost and latency constraints, model compression techniques like distillation [Hinton et al. 2015; Li et al. 2020d; Sanh et al. 2019], quantization [Polino et al. 2018; Gholami et al. 2021; Zhou et al. 2018], pruning [LeCun et al. 1990; Gordon et al. 2020; McCarley et al. 2019; Wang et al. 2019c; Sajjad et al. 2020], and sparsity [Gale et al. 2020; Elsen et al. 2020] could aid deployment by transforming larger models to obtain desired inference-time properties. These techniques were originally intended for smaller models (e.g., BERT-L) in low-memory environments (e.g., mobile phones), but are now necessary to handle the extreme scale of modern foundation models in datacenter deployments. Parallelization techniques like tensor model parallelism [Shoeybi et al. 2019], traditionally used for training, might also be useful to reduce inference latency, and also provide additional memory capacity across GPUs to fit the model’s parameters.

In addition to these practical constraints, increases in the size and complexity of foundation models and the datasets used to train them pose new challenges to model and dataset lifecycle management. Since models with a large number of parameters are hard to manually inspect by humans, we need better systems for automated dataset curation (§4.6: data) and model quality assurance. Techniques like behavioral testing [Ribeiro et al. 2020] and model assertions [Kang et al. 2020] facilitate easier model maintenance in production by providing analogs to unit tests, runtime monitoring (in the form of test-time assertions), and continuous model improvement (as new inputs come in) for models deployed in end applications. These tools can help address issues of fairness and bias (§5.1: fairness), and reduce model mispredictions.

## Links

- Parent section: [4.5 Systems](/papers/foundation-models/4-5-systems.md)
- Previous section: [4.5.3 Execution and programming models.](/papers/foundation-models/4-5-3-execution-and-programming-models.md)
- Next section: [4.6 Data](/papers/foundation-models/4-6-data.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)

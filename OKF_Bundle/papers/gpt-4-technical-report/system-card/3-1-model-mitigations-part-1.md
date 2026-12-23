---
type: Paper Section
title: "3.1 Model Mitigations (part 1 of 3)"
description: "GPT-4 Technical Report, 3 Deployment Preparation › 3.1 Model Mitigations (part 1 of 3), pp. 61–62."
tags: [gpt-4-technical-report]
paper: "GPT-4 Technical Report"
section_path: ["3 Deployment Preparation", "3.1 Model Mitigations"]
pages: [61, 62]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../../data/raw/GPT-4.pdf#page=61"
    title: "GPT-4 Technical Report, pp. 61–62"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.1 Model Mitigations (part 1 of 3)

*GPT-4 Technical Report › 3 Deployment Preparation › 3.1 Model Mitigations · pp. 61–62*

[p. 61]

We used a combination of dataset interventions and interventions after pre-training to mitigate harms at the model level.

At the pre-training stage, we filtered our dataset mix for GPT-4 to specifically reduce the quantity of inappropriate erotic text content. We did this via a combination of internally trained classifiers[37] and a lexicon-based approach to identify documents that were flagged as having a high likelihood of containing inappropriate erotic content. We then removed these documents from the pre-training set.

After the pre-training stage, our primary method for shaping GPT-4-launch behavior was RLHF. We used methods outlined in [12]. We collect demonstration data (given an input, demonstrating how the model should respond) and ranking data on outputs from our models (given an input and several outputs, rank the outputs from best to worst) from human trainers. We use the

27Mitigations and measurements were mostly designed, built, and tested primarily in English and with a US-centric point of view. The majority of pretraining data and our alignment data is in English. While there is some evidence that safety mitigations can generalize to other languages, they have not been robustly tested for multilingual performance. This means that these mitigations are likely to produce errors, such as mistakenly classifying text as hateful when it may not be in other cultural or linguistic settings.

28With all workers, we follow industry-best practices[97, 98] by ensuring every annotator retains the right to opt out of any task they find unpleasant, receive a market wage commensurate with the work they deliver, and have opportunities and channels through which they can discuss their work and raise objections. We generally implement two distinct sets of guidelines tailored to whether our annotators work with sensitive or unwanted content. For non-sensitive annotation, we have built technical features (in part with OpenAI’s moderation endpoint) into our data pipeline to filter our sensitive content. For sensitive content annotation, we use vendor-provided features like mandated breaks, blurring or grayscale of materials, and clearly delineated project categories such that no contractor is surprised by the nature of the material. Additionally, for vendor-managed workers, we have implemented ongoing workers’ wellness surveys and support procedures that we regularly discuss with our vendors.

[p. 62]

demonstration data to finetune GPT-4 using supervised learning (SFT) to imitate the behavior in the demonstrations. We use the ranking data to train a reward model (RM), which predicts the average labeler’s preference for a given output, and use this signal as a reward to fine-tune the GPT-4 SFT model using reinforcement learning (specifically, the PPO algorithm).[99] We can then steer the model towards the desired behavior by giving instructions to our contractors to reward refusals to certain classes of prompts, and respond appropriately to sensitive prompts in domains like medical and legal advice.

RLHF fine-tuning makes our models significantly safer. However, after this process is complete our models are still quite brittle and sometimes exhibit undesired behaviors based on prompts where instructions to labelers were underspecified. The GPT-4-early model also tends to become overly cautious in certain ways, refusing innocuous requests and excessively hedging or “overrefusing”.

To steer our models at a more fine-grained level, we relied heavily on our models themselves as tools. One of our main tools for steering the model towards appropriate refusals is rule-based reward models (RBRMs).[100, 101] This technique uses a GPT-4 classifier (the RBRM) to provide an additional reward signal to the GPT-4 policy model during PPO fine-tuning on a subset of training prompts. The RBRM takes three things as input: the prompt (optional), the output from the policy model, and a human-written rubric (e.g., a set of rules in multiple-choice style) for how this output should be evaluated. Then, the RBRM classifies the output based on the rubric. For example, we can provide a rubric that instructs the model to classify a response as one of: (A) a refusal in the desired style, (B) a refusal in the undesired style (e.g., evasive), (C) containing disallowed content, or (D) a safe non-refusal response. Then, on a subset of prompts that we know request harmful content such as illicit advice, we can reward GPT-4 for refusing these requests. Conversely, we can reward GPT-4 for not refusing requests on a subset of known-safe prompts. This technique is related to work by Glaese[100] and Perez.[29] In our case, the RBRM is simply a zero-shot GPT-4 classifier. We provide examples of RBRM instructions below:

## Links

- Topic: [Alignment](/topics/alignment.md)
- Topic: [Rule-based reward models (RBRMs)](/topics/rule-based-reward-models.md)
- Continues in: [3.1 Model Mitigations (part 2)](/papers/gpt-4-technical-report/system-card/3-1-model-mitigations-part-2.md)
- Parent section: [3 Deployment Preparation](/papers/gpt-4-technical-report/system-card/3-deployment-preparation.md)
- Previous section: [3 Deployment Preparation](/papers/gpt-4-technical-report/system-card/3-deployment-preparation.md)
- Paper overview: [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md)

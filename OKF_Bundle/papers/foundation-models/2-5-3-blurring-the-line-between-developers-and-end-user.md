---
type: Paper Section
title: "2.5.3 Blurring the line between developers and end-users."
description: "Foundation Models report, 2 CAPABILITIES › 2.5 Interaction › 2.5.3 Blurring the line between developers and end-users., pp. 46–47."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["2 CAPABILITIES", "2.5 Interaction", "2.5.3 Blurring the line between developers and end-users."]
pages: [46, 47]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=46"
    title: "On the Opportunities and Risks of Foundation Models, pp. 46–47"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.5.3 Blurring the line between developers and end-users.

*On the Opportunities and Risks of Foundation Models › 2 CAPABILITIES › 2.5 Interaction › 2.5.3 Blurring the line between developers and end-users. · pp. 46–47*

[p. 46]

Today, the line that separates the developers of AI models and end-users is rigid — it is rarely the case that an end-user has the data, computing resources, and expertise to be able to develop a new model that suits one’s values and needs well. While a generic model (i.e., one that is not specific to a specific user or community) could be sufficient in some cases, recent years have seen an increasing number of scenarios in which such models fail to serve users. For instance, a text classification

19https://github.com/nerdyrodent/VQGAN-CLIP

20https://www.landr.com/

21https://copilot.github.com/

22https://play.aidungeon.io/main/home

23https://powerapps.microsoft.com/en-us/

24https://copilot.github.com/

[p. 47]

model designed to identify problematic comments for one online community might work well for that community but will fail in others whose norms and cultures may differ significantly (e.g., NSFW communities on Reddit might be more tolerant of certain content, while science communities might reject seemingly mundane anecdotes that are not based on scientific research) [Chandrasekharan et al. 2018]. In another example, AI-powered sensors and robotics tools designed for one target population may fail without the ability to quickly adapt in-context for users with different abilities and needs [Karamcheti et al. 2021]. While recent work has presented promising avenues for future research on how end-users may be able to co-create AI models by manually providing models’ parameters or datasets (e.g., WeBuildAI [Lee et al. 2019]), the results are still preliminary and often focus on rudimentary models.

If foundation models can sufficiently lower the difficulty threshold for building AI-infused applications, they could present an important opportunity to more tightly couple users’ needs and values with the models’ behaviors by allowing users to actively partake in the development process of the models. Recent work has shown that GPT-3, for example, can robustly perform classification tasks in a few-shot or even in zero-shot fashion when given an adequate task description in its natural language prompt [Brown et al. 2020]. An online community trying to moderate its own content might be able to leverage such a capability to create bespoke AI classifiers that filter content based on classification task descriptions that the community has agreed on (of course, this power could also be instead misused to silence the voices of certain members within the community — we point to §5.2: misuse for further discussion on this topic). In addition, the powerful in-context learning capabilities that foundation models will exhibit may allow foundation model-powered applications to more effectively optimize their interfaces on a per-user basis. This could open doors to tackling many salient problems in human-computer and robot interaction such as balancing the power of users’ direct manipulation and automation in mixed-autonomy settings.

Of course, there will still be important challenges that we would need to overcome to truly realize this potential for blurring the line between users and developers. These challenges include mitigating existing biases in foundation models, as well as making the models’ behavior more robust and manageable even for non-ML experts (compared to ML experts, it could be even more difficult for non-ML experts to understand the full capacities and mechanisms of foundation models, which can lead to unexpected pitfalls in the development cycle [Yang et al. 2018]). Future work should explore how foundation models could be situated in the context of interactive machine learning and study how we can support even those with limited experience with machine learning to leverage these models in a robust manner. Nonetheless, the ability for end-users to be involved in developing AI-infused applications is an exciting opportunity that could introduce a new paradigm for how we will interact with these applications in the future.

## Links

- Parent section: [2.5 Interaction](/papers/foundation-models/2-5-interaction.md)
- Previous section: [2.5.2 Impact on end-user interaction with AI-infused applications.](/papers/foundation-models/2-5-2-impact-on-end-user-interaction-with-ai-infused-ap.md)
- Next section: [2.6 Philosophy of understanding](/papers/foundation-models/2-6-philosophy-of-understanding.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)

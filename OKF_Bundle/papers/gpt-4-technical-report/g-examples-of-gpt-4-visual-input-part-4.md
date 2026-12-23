---
type: Paper Section
title: "G Examples of GPT-4 Visual Input (part 4 of 5)"
description: "GPT-4 Technical Report, G Examples of GPT-4 Visual Input (part 4 of 5), pp. 34–38."
tags: [gpt-4-technical-report]
paper: "GPT-4 Technical Report"
section_path: ["G Examples of GPT-4 Visual Input"]
pages: [34, 38]
part: [4, 5]
sources:
  - id: pdf
    resource: "../../../data/raw/GPT-4.pdf#page=34"
    title: "GPT-4 Technical Report, pp. 34–38"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# G Examples of GPT-4 Visual Input (part 4 of 5)

*GPT-4 Technical Report › G Examples of GPT-4 Visual Input · pp. 34–38*

[p. 34]

Step 1: From the provided chart, we see that the average daily meat consumption for Georgia is 79.84 grams per person per day. Step 2: From the chart, we see that the average daily meat consumption for Western Asia is 69.62 grams per person per day. Step 3: Add the values from steps 1 and 2. 79.84 g (Georgia) + 69.62 g (Western Asia) = 149.46 g So, the sum of average daily meat consumption for Georgia and Western Asia is 149.46 grams per person per day.

**Table 14.** Example prompt demonstrating GPT-4’s visual input capability. The prompt consists of a question which requires reading information from a chart and performing computation.

[p. 35]

GPT-4 visual input example, École Polytechnique Exam Question:

User

Answer question I.1.a. Think step-by-step.

GPT-4 To answer question I.1.a, we need to express the temperature T(x) in every point of the conductive bar, which is characterized by the abscissa x. We are given that T(0) = T0 and T(L) = T b.

For a stationary regime, the heat equation for the one-dimensional heat conduction in the bar is: d2T /dx2 = 0 Integrating once, we get:

dT /dx = C1

Integrating a second time: T(x) = C1x + C2

To determine the constants C1 and C2, we use the boundary conditions: T(0) = T0, which gives C2 = T0 T(L) = T b, which gives C1 = (T b − T0)/L

Finally, the expression for T(x) is: T(x) = (T b − T0) ∗ (x/L) + T0 This represents a linear temperature profile along the conductive bar, with a slope

**Table 15.** Example prompt demonstrating GPT-4’s visual input capability. The prompt consists of a question which requires understanding a physics problem with a diagram written in French and solving it using chain-of-thought prompting.

[p. 36]

GPT-4 visual input example, Extreme Ironing:

User

What is unusual about this image?

Source: [https://www.barnorama.com/wp-content/uploads/2016/12/03-Confusing-Pictures.jpg](https://www.barnorama.com/wp-content/uploads/2016/12/03-Confusing-Pictures.jpg)

GPT-4 The unusual thing about this image is that a man is ironing clothes on an ironing board attached to the roof of a moving taxi.

**Table 16.** Example prompt demonstrating GPT-4’s visual input capability. The prompt requires image understanding.

[p. 37]

GPT-4 visual input example, Pixel to Paper Summaries:

User

Below is part of the InstuctGPT paper. Could you read and summarize it to me?

GPT-4 The InstructGPT paper focuses on training large language models to follow instructions with human feedback. The authors note that making language models larger doesn’t inherently make them better at following a user’s intent. Large models can generate outputs that are untruthful, toxic, or simply unhelpful.

To address this issue, the authors fine-tune language models on a wide range of tasks using human feedback. They start with a set of labeler-written prompts and responses, then collect a dataset of labeler demonstrations of the desired model behavior. They fine-tune GPT-3 using supervised learning and then use reinforcement learning from human feedback to further fine-tune the model. The resulting model, called InstructGPT, shows improvements in truthfulness and reductions in toxic output generation while having minimal performance regressions on public NLP datasets.

The authors conclude that fine-tuning with human feedback is a promising direction for aligning language models with human intent.

User

Could you explain the process described in Figure 2?

GPT-4 Figure 2 in the InstructGPT paper illustrates the three steps of their method:

1. Supervised fine-tuning (SFT): They collect demonstration data, which consists of labeler-written prompts and desired output behavior. This data is used to fine-tune GPT-3 with supervised learning.

2. Reward model (RM) training: They collect comparison data, where a labeler ranks the outputs from several model samples (from best to worst). This data is used to train the reward model.

3. Reinforcement learning using Proximal Policy Optimization (PPO): They optimize a policy against the reward model using reinforcement learning. For each new prompt sampled from the dataset, the policy generates an output. The reward model calculates a reward for the output, and the reward is used to update the policy using the PPO algorithm.

These three steps are iteratively performed to train the InstructGPT model, which aims to generate outputs that align better with human preferences and follow instructions more effectively.

**Table 17:** Example prompt demonstrating GPT-4’s visual input capability.

[p. 38]

GPT-4 visual input example, Chicken Nugget Map:

User

Can you explain this meme?

GPT-4 This meme is a joke that combines two unrelated things: pictures of the earth from space and chicken nuggets.

The text of the meme suggests that the image below is a beautiful picture of the earth from space. However, the image is actually of chicken nuggets arranged to vaguely resemble a map of the world.

## Links

- Previous part: [G Examples of GPT-4 Visual Input (part 3)](/papers/gpt-4-technical-report/g-examples-of-gpt-4-visual-input-part-3.md)
- Continues in: [G Examples of GPT-4 Visual Input (part 5)](/papers/gpt-4-technical-report/g-examples-of-gpt-4-visual-input-part-5.md)
- Paper overview: [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md)

---
type: Paper Section
title: "E.1 Explanation Agent Mismatches (part 2 of 2)"
description: "Sparks of AGI, E Additional Interpretability Examples › E.1 Explanation Agent Mismatches (part 2 of 2), p. 143."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["E Additional Interpretability Examples", "E.1 Explanation Agent Mismatches"]
pages: [143, 143]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=143"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, p. 143"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# E.1 Explanation Agent Mismatches (part 2 of 2)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › E Additional Interpretability Examples › E.1 Explanation Agent Mismatches · p. 143*

[p. 143]

GPT-4 vs text-davinci-003 A linear regression model has been trained to predict housing price based on several input features. The model’s learned coefficients for each input feature are: Feature | Coefficient ------------------------ Bedrooms | 50000 Bathrooms | 25000 HasPool | 30000 Intercept | 100000 Using this model, a house that has a pool, 4 bedrooms, and 3 bathrooms was calculated to have a price of \$405,000. ---- You are an expert statistician asked to answer some questions about this model. Q: "How much would the price of the house change if it had 2 more bedrooms, 1 more bathroom, and no pool?" **GPT-4:** A: "To answer this question, we need to use the model’s coefficients to estimate how much each feature contributes to the price of the house. We can do this by multiplying the coefficient of each feature by the change in the value of that feature, and then adding or subtracting the results from the orig inal price. For example, if the house had 2 more bedrooms, that would increase the price by 2 \* 50000 = 100000. If the house had 1 more bathroom, that would increase the price by 1 \* 25000 = 25000. If the house had no pool, that would decrease the price by 1 \* 30000 = 30000. Therefore, the total change in the price of the house would be: 100000 + 25000 - 30000 = 95000 This means that the new price of the house would be: 405000 + 95000 = 500000 So, the price of the house would change by \$95,000 and the new price would be \$500,000." **text-davinci-003:** A: "The price of the house would increase by 150, 000, from405,000 to \$555,000."

Figure E.5: Sufficiently good language models like GPT-4 can explain the outputs of other models

too, as long as they can emulate them. In this case, PG is a linear model and PE is a statistician.

As GPT-4 is able to emulate both of them well (and generally meets the 4 conditions for good

functional explanations), we get a useful explanation of another model.

## Links

- Previous part: [E.1 Explanation Agent Mismatches (part 1)](/papers/sparks-of-agi/e-1-explanation-agent-mismatches-part-1.md)
- Next section: [F Additional examples for interaction with the world](/papers/sparks-of-agi/f-additional-examples-for-interaction-with-the-world-part-1.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)

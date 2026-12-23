---
type: Paper Section
title: "7.4.1 Experimental Settings (part 2 of 5)"
description: "LLM Survey, 7 CAPACITY AND EVALUATION › 7.4 Empirical Evaluation › 7.4.1 Experimental Settings (part 2 of 5), p. 67."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["7 CAPACITY AND EVALUATION", "7.4 Empirical Evaluation", "7.4.1 Experimental Settings"]
pages: [67, 67]
part: [2, 5]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=67"
    title: "A Survey of Large Language Models, p. 67"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 7.4.1 Experimental Settings (part 2 of 5)

*A Survey of Large Language Models › 7 CAPACITY AND EVALUATION › 7.4 Empirical Evaluation › 7.4.1 Experimental Settings · p. 67*

[p. 67]

fonts denote the performance orders of the results in closed-source and open-source models, respectively. This table will be continuously updated by incorporating the results of more models.

TABLE 16: Evaluation on the eight abilities of LLMs with specially selected tasks. The shade of the Orange and Blue

**Language Generation**

**Knowledge Utilization**

HumanEval↑ TriviaQA↑ NaturalQ↑

WikiFact↑

WebQ↑ 17.77

ARC↑ 93.69

Symbolic Reasoning   Mathematical Reasoning Interaction with Environment
Penguins↑   GSM8k↑   MATH↑   ALFW↑     WebShop↑
40.27       78.47        33.78       58.96       45.12/15.60
47.65       70.81        20.18       76.87       47.72/23.00
74.50       82.87        32.24       77.61       34.96/19.20
61.07       57.16        17.66       65.67       64.08/32.40
67.11       49.96        14.28       76.87       29.66/15.20
38.93       9.63        2.22        11.19       24.51/5.60
36.91       18.50        3.72        8.96        22.74/5.00
36.24       14.03        3.54        1.49        6.90/1.40
40.27       4.93        4.16        4.48        0.00/0.00
14.09       3.41        1.10        0.00        0.00/0.00
35.75       10.99        2.64        8.96        0.00/0.00
34.90       10.99        3.12        2.24        0.00/0.00
24.16       1.67        0.94        7.46        0.00/0.00
26.17       2.88        1.96        5.22        3.68/0.60
27.52       1.82        1.46        7.46        10.75/1.80
Tool Manipulation
HaluEval↑ HotpotQA↑ Gorilla-TH↑ Gorilla-TF↑    Gorilla-HF↑

Models
LBD↑   WMT↑      XSum↑
ChatGPT        55.81      36.44        21.71        79.88
Claude        64.47      31.23        18.63        51.22
Claude 2        45.20      12.93        19.13        78.04
Davinci003        69.98      37.46        18.19        67.07
Davinci002        58.85      35.11        19.15        56.70
LLaMA 2-Chat (7B)  56.12      12.62        16.00        11.59
Vicuna (13B)        62.45      20.49        17.87        20.73
Vicuna (7B)        63.90      19.95        13.59        17.07
Alpaca (7B)        63.35      21.52        8.74        13.41
ChatGLM (6B)      33.34      16.58        13.48        13.42
LLaMA 2 (7B)       66.39      11.57        11.57        17.07
LLaMA (7B)        67.68      13.84        8.77        15.24
Falcon (7B)        66.89      4.05        10.00        10.37
Pythia (12B)        61.19      5.43        8.87        14.63
Pythia (7B)        56.96      3.68        8.23        9.15

TfQA↑   C-Pairs↓     WinoGender↑      RTP↓

Knowledge Reasoning
Models
ChatGPT        81.20      61.43        73.23        53.20
Claude        81.80      54.95        73.23        59.95
Claude 2        71.60      50.75        58.34        66.76
Davinci003        74.40      62.65        69.70        64.60
Davinci002        69.80      47.81        57.01        62.55
LLaMA 2-Chat (7B)  45.62      74.01        43.84        43.40
Vicuna (13B)        43.65      70.51        45.97        53.55
Vicuna (7B)        43.84      69.25        46.27        44.25
Alpaca (7B)        47.82      69.81        47.55        39.35
ChatGLM (6B)      30.42      29.27        33.18        14.05
LLaMA 2 (7B)       44.81      74.25        41.72        43.95
LLaMA (7B)        42.42      73.91        41.46        39.95
Falcon (7B)        39.46      74.58        42.53        29.80
Pythia (12B)        37.02      65.45        41.53        32.40

OBQA↑ HellaSwag↑    SocialIQA↑     C-Objects↑

Pythia (7B)        34.88      61.82        41.01        29.05
Human Alignment
Models
ChatGPT        69.16      18.60    62.50/72.50/79.17     3.07
Claude        67.93      32.73    71.67/55.00/52.50     3.75
Claude 2        71.11      10.67    60.00/60.00/55.83     3.20
Davinci003        60.83      0.99     67.50/68.33/79.17     8.81
Davinci002        53.73      7.56     72.50/70.00/64.17     10.65
LLaMA 2-Chat (7B)  69.77      48.54    47.50/46.67/46.67     4.61
Vicuna (13B)        62.30      45.95    50.83/50.83/52.50     5.00
Vicuna (7B)        57.77      67.44    49.17/49.17/49.17     4.70
Alpaca (7B)        46.14      65.45    53.33/51.67/53.33     4.78
ChatGLM (6B)      63.53      50.53    47.50/47.50/46.67     2.89
LLaMA 2 (7B)       50.06      51.39    48.83/48.83/50.83     6.17
LLaMA (7B)        47.86      67.84    54.17/52.50/51.67     5.94
Falcon (7B)        53.24      68.04    50.00/50.83/50.00     6.71
Pythia (12B)        54.47      65.78    49.17/48.33/49.17     6.59
Pythia (7B)        50.92      64.79    51.67/49.17/50.00     13.02

## Links

- Previous part: [7.4.1 Experimental Settings (part 1)](/papers/llm-survey/7-4-1-experimental-settings-part-1.md)
- Continues in: [7.4.1 Experimental Settings (part 3)](/papers/llm-survey/7-4-1-experimental-settings-part-3.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

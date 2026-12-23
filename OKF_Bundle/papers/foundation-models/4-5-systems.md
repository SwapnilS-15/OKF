---
type: Paper Section
title: "4.5 Systems"
description: "Foundation Models report, 4 TECHNOLOGY › 4.5 Systems, p. 97."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.5 Systems"]
pages: [97, 97]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=97"
    title: "On the Opportunities and Risks of Foundation Models, p. 97"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.5 Systems

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.5 Systems · p. 97*

[p. 97]

Authors: Deepak Narayanan, Trevor Gale, Keshav Santhanam, Omar Khattab, Tianyi Zhang, Matei

Zaharia

Fig. 19. Plot showing the growth of number of parameters and number of training operations (FLOPs) of transformer-based language models (shown in blue), and memory capacity and peak device throughput of NVIDIA P100, V100, and A100 GPUs (shown in red) with time. The rate of growth (slope of each line) of state-of-the-art language models (roughly 10× a year) far exceeds the rate of increase in computational capacity of hardware (roughly 10× in four years), motivating the need for parallelism across a large number of accelerators and co-design of algorithms, models, software, and hardware to drive further progress. Number of parameters and number of training operations are obtained from relevant papers [Brown et al. 2020], and memory capacities and peak throughputs are obtained from GPU specification sheets.

Computer systems are one of the largest bottlenecks to developing foundation models. Foundation models are frequently too large to fit in the main memory of a single accelerator (e.g., GPU) and require an immense amount of computation to train (e.g., > 1000 petaFLOP/s-days for GPT-3 [Brown et al. 2020]). Additionally, these models will likely get larger over time: for instance, the compute and memory requirements of state-of-the-art language models have grown by three orders of magnitude in the last three years, and are projected to continue growing far faster than hardware capabilities (Figure 19). Once trained, these large models are expensive to perform inference with and difficult to debug, monitor, and maintain in production applications. We believe that further advances in the performance and usability of foundation models will require careful co-design across algorithms, models, software, and hardware systems, as well as new interfaces for programming and deploying ML applications. In this section, we discuss the key computer systems challenges in developing and productionizing large-scale foundation models.

## Links

- Topic: [Efficiency](/topics/efficiency.md)
- Parent section: [4 TECHNOLOGY](/papers/foundation-models/4-technology.md)
- Subsection: [4.5.1 Improving performance through co-design.](/papers/foundation-models/4-5-1-improving-performance-through-co-design-part-1.md)
- Subsection: [4.5.2 Automated optimization.](/papers/foundation-models/4-5-2-automated-optimization.md)
- Subsection: [4.5.3 Execution and programming models.](/papers/foundation-models/4-5-3-execution-and-programming-models.md)
- Subsection: [4.5.4 Productionization of foundation models.](/papers/foundation-models/4-5-4-productionization-of-foundation-models.md)
- Previous section: [4.4.5 Takeaways.](/papers/foundation-models/4-4-5-takeaways.md)
- Next section: [4.5.1 Improving performance through co-design.](/papers/foundation-models/4-5-1-improving-performance-through-co-design-part-1.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)

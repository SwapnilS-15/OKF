---
type: Paper Section
title: "4.5.2 Automated optimization."
description: "Foundation Models report, 4 TECHNOLOGY › 4.5 Systems › 4.5.2 Automated optimization., p. 99."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.5 Systems", "4.5.2 Automated optimization."]
pages: [99, 99]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=99"
    title: "On the Opportunities and Risks of Foundation Models, p. 99"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.5.2 Automated optimization.

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.5 Systems › 4.5.2 Automated optimization. · p. 99*

[p. 99]

Another important challenge in systems is to automate the application of optimizations that straddle algorithms, models, software, and hardware. While many optimizations and parallelization strategies are complementary, identifying the most effective combination of optimizations is challenging since the joint search space grows combinatorially and optimizations interact in non-trivial ways [Narayanan et al. 2021b]. Foundation models heighten the need for automated optimization as manual experimentation is extremely expensive and time-consuming at the scale of thousands of GPUs.

Recent work in this area has focused on systems targeting semantics-preserving optimizations. In particular, systems have been proposed to automatically discover mathematically-equivalent graph substitutions [Jia et al. 2019a; Wang et al. 2021c], facilitate the distributed execution of operator graphs through both high-level APIs and low-level compilers [Rasley et al. 2020; Mandeep Baines 2021; Bradbury et al. 2018; Shazeer et al. 2018; Lepikhin et al. 2020], and automate the selection of hybrid distribution strategies [Jia et al. 2019b; Santhanam et al. 2021]. These systems have helped deploy many foundation models in industry [Fedus et al. 2021; M2M-100 2020; Turing-NLG 2020].

Unfortunately, automated optimization becomes much harder when composing semanticsaltering optimizations (§4.5.1: systems-co-design), as it is often unclear how to jointly model the statistical impacts of these techniques (e.g., how many training iterations are needed to reach a specific accuracy?). We will therefore need new software tools, libraries, and compilers to automatically identify compositions of optimizations that target comprehensive metrics like timeto-accuracy [Coleman et al. 2017; Mattson et al. 2020]. Building such tools will require tight collaboration between systems and machine learning experts.

## Links

- Parent section: [4.5 Systems](/papers/foundation-models/4-5-systems.md)
- Previous section: [4.5.1 Improving performance through co-design.](/papers/foundation-models/4-5-1-improving-performance-through-co-design-part-2.md)
- Next section: [4.5.3 Execution and programming models.](/papers/foundation-models/4-5-3-execution-and-programming-models.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)

---
type: Paper Section
title: "4.2.3 Paths forward."
description: "Foundation Models report, 4 TECHNOLOGY › 4.2 Training › 4.2.3 Paths forward., pp. 83–84."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.2 Training", "4.2.3 Paths forward."]
pages: [83, 84]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=83"
    title: "On the Opportunities and Risks of Foundation Models, pp. 83–84"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.2.3 Paths forward.

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.2 Training › 4.2.3 Paths forward. · pp. 83–84*

[p. 83]

We close with some important goals for the future of foundation model training.

**Out-of-the-box SSL** Right now, SSL objectives are highly domain-specific: different methods currently prevail in natural language processing, computer vision, and speech processing. This has two major disadvantages: First, these different techniques make it challenging to grasp the common threads and scientific principles underlying why each of these methods work. Second, this domain-specificity requires developing new foundation model training methods from scratch for each new field, including medical, scientific, and new multimodal settings. A more general objective for efficiently training foundation models on any kind of data would represent a significant milestone for the foundation model training community [Tamkin et al. 2021b].

**Obtaining a rich training signal** It is clear that not all training objectives are made equal — some are radically more efficient than others, translating into far more capable foundation models for a given compute budget. Are there training methods orders of magnitude more efficient than those currently known? If so, how can we find them? These investigations will be shaped by many forces, including what future software and hardware advances (§4.5: systems) make possible. We also need not view data (§4.6: data) and training algorithms as independent factors: not only does the

53For example, autoregressive models like GPT-3 enable prefix-based conditioning, while denoising models like T5 or BERT facilitate the use of bidirectional context to replace arbitrary-length spans or fix typos.

54Other kinds of generative approaches less studied in a foundation modeling context include diffusion and score-based models [Sohl-Dickstein et al. 2015; Song and Ermon 2019; Ho et al. 2020], VAEs [Kingma and Welling 2014], flow models [Dinh et al. 2015; Kingma and Dhariwal 2018], and GANs [Goodfellow et al. 2014] — it remains to be seen whether these or other future approaches can also enable learning as diverse variety of capabilities as autoregressive or denoising approaches.

55See §2.2: vision and §2.1: language for more discussion of multimodality in vision and language specifically

[p. 84]

quality and availability of the data influence the training signal, but the training algorithm itself could adaptively seek out or construct richer training examples as the model improves to accelerate learning [Tamkin et al. 2021c].

**Goal-directed training of foundation models.** Adaptation methods such as prompting (§4.3: adaptation) draw on emergent properties that result almost as an afterthought of training. Can we train foundation models where the ability to understand and reliably carry out goals in a complex world is part of the model’s training objective? A focus on developing general capabilities distinguishes this direction from the goal of adapting an existing foundation model to a specific task via reinforcement learning (e.g., Stiennon et al. [2020]). Instead, one might imagine more sophisticated versions of current methods which acquire a diverse range of real-world capabilities from raw online [Klyubin et al. 2005; Singh et al. 2005; Salge et al. 2013; Shakir Mohamed 2015; Florensa et al. 2017; Pathak et al. 2017; Haber et al. 2018] or offline [Precup et al. 2000; Lange et al. 2012; Ajay et al. 2021; Yang and Nachum 2021; Schwarzer et al. 2021] interactions, without the need for human annotations or task construction. Such methods might use techniques quite similar to existing SSL algorithms: e.g., training sequence models in goal-directed contexts where they can be directly asked to carry out certain tasks via conditioning (e.g., UDRL [Schmidhuber 2019; Srivastava et al. 2019] or Decision Transformer [Chen et al. 2021b]; also see §2.3: robotics). The complex behaviors that have already emerged in simple interactive environments [Baker et al. 2020] suggest multitask, multiagent, and multimodal goal-directed training of foundation models as an interesting avenue for future study.

56Including any undesirable or biased capabilities (§5.1: fairness)

## Links

- Topic: [Self-supervised pre-training](/topics/self-supervised-pretraining.md)
- Parent section: [4.2 Training](/papers/foundation-models/4-2-training.md)
- Previous section: [4.2.2 Design trade-offs in current SSL methods.](/papers/foundation-models/4-2-2-design-trade-offs-in-current-ssl-methods-part-2.md)
- Next section: [4.3 Adaptation](/papers/foundation-models/4-3-adaptation.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)

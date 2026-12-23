---
type: Paper Section
title: "4.3.1 Methods for foundation model adaptation. (part 1 of 2)"
description: "Foundation Models report, 4 TECHNOLOGY › 4.3 Adaptation › 4.3.1 Methods for foundation model adaptation. (part 1 of 2), pp. 85–86."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.3 Adaptation", "4.3.1 Methods for foundation model adaptation."]
pages: [85, 86]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=85"
    title: "On the Opportunities and Risks of Foundation Models, pp. 85–86"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.3.1 Methods for foundation model adaptation. (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.3 Adaptation › 4.3.1 Methods for foundation model adaptation. · pp. 85–86*

[p. 85]

Many methods for adapting foundation models have been proposed, making the decision of which adaptation procedure to use for a particular problem or compute environment difficult. We emphasize three factors of particular importance for practitioners to consider when selecting an adaptation procedure: (1) the compute budget (specifically storage and memory); (2) the amount of task-specific data available; and (3) extent of access to foundation model gradients.

[p. 86]

**Factor 1: Compute budget.** For foundation models with billions or trillions of parameters, finetuning all model parameters may demand prohibitively large memory. Also, separately fine-tuning for many tasks can incur unacceptable storage costs. There are many works that propose methods to reduce the storage for adapting foundation models, and we refer to this class of lightweight adaptation methods as low-storage adaptation. Typically, methods in this class freeze most of the pretrained foundation model parameters and only learn a relatively small number of task-specific parameters (either by fine-tuning some pretrained parameters or by adding altogether new modules), reducing the storage overhead for each task.

The key design decision for such algorithms is the choice of parameters to be adapted. Perhaps the simplest approach is to tune only the final layer of the pretrained model, while other works tune only the model’s bias vectors [Zaken et al. 2021], low-rank residuals to model weight tensors [Hu et al. 2021], or masks over model parameters [Zhao et al. 2020b]. Another line of research tunes “soft” prompts [Li and Liang 2021; Qin and Eisner 2021; Liu et al. 2021e; Lester et al. 2021; Hambardzumyan et al. 2021], corresponding to sequences of arbitrary parameter vectors rather than embeddings of the model’s vocabulary, and conditions the foundation model on these prompts by concatenation with input activations, either at the input layer or at all layers. Another approach freezes all model parameters and interleaves new MLP modules with trainable parameters between existing model layers [Houlsby et al. 2019]. While these lightweight adaptation techniques seem to trade off parameter efficiency and performance on downstream tasks, they sometimes achieve comparable performance to full fine-tuning, despite updating 1000× fewer parameters [Zaken et al. 2021; Li and Liang 2021; Hu et al. 2021]. Lester et al. [2021] shows an instance when the performance gap between full fine-tuning and lightweight adaptation vanishes as the model size increases. We remain uncertain how lightweight adaptation techniques scale as model size increases [Aghajanyan et al. 2020]. Because GPU memory is typically a more limiting resource than disk storage, low-memory adaptation procedures are perhaps even more critical to democratizing foundation models than low-storage adaptation procedures. Various techniques for low-memory model training have been proposed, which can be directly applied to fine-tuning-based adaptation procedures (§4.5: systems). However, some low-memory procedures such as gradient checkpointing [Chen et al. 2016] trade off computation and memory, potentially exacerbating the significant energy consumption of foundation models [Bender et al. 2021].

**Factor 2: Data availability.** Task specialization mostly demands task-specific labeled data as training signals. However, the cost of annotation varies greatly across tasks and languages; for example, annotating MRI data requires expert medical knowledge, whereas labeling sentiment for English texts requires only common sense judgement. When adaptation data is plentiful, we might apply traditional fine-tuning approaches or their lightweight counterparts. In low-resource language-based settings, combining prompting and fine-tuning has been shown to be a promising direction [Schick and Schütze 2021a,b; Gao et al. 2020c; Perez et al. 2021; IV et al. 2021; Min et al. 2021]. Le Scao and Rush [2021] shows that a well-tuned prompt can be worth around 100 training examples, and fine-tuning a carefully prompted foundation model is significantly more data-efficient than fine-tuning an unconditioned foundation model.

**Factor 3: Access to foundation model gradients.** Despite the significant impact of foundation models on some research communities, little standardization of distribution practices exists for large scale foundation models (with more than 50 billion parameters). As we gradually become aware of the potential hazards from the misuse of foundation models (see §5.2: misuse), providing access to all

57Prompts are an exception, although we might consider prompts to implicitly represent the information contained in a batch of labeled data [Le Scao and Rush 2021].

## Links

- Topic: [Adaptation and fine-tuning](/topics/adaptation-and-fine-tuning.md)
- Topic: [Parameter-efficient fine-tuning (PEFT)](/topics/parameter-efficient-fine-tuning.md)
- Continues in: [4.3.1 Methods for foundation model adaptation. (part 2)](/papers/foundation-models/4-3-1-methods-for-foundation-model-adaptation-part-2.md)
- Parent section: [4.3 Adaptation](/papers/foundation-models/4-3-adaptation.md)
- Previous section: [4.3 Adaptation](/papers/foundation-models/4-3-adaptation.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)

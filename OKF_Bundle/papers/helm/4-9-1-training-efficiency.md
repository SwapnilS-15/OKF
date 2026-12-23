---
type: Paper Section
title: "4.9.1 Training efficiency"
description: "HELM, 4 General metrics › 4.9 Efficiency › 4.9.1 Training efficiency, pp. 33–34."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["4 General metrics", "4.9 Efficiency", "4.9.1 Training efficiency"]
pages: [33, 34]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=33"
    title: "Holistic Evaluation of Language Models, pp. 33–34"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.9.1 Training efficiency

*Holistic Evaluation of Language Models › 4 General metrics › 4.9 Efficiency › 4.9.1 Training efficiency · pp. 33–34*

[p. 33]

For each model, we report the **energy cost (in kWh)** of training as well as the **CO**2 **emitted (in kilograms)** to train the model as recommended by a growing body of work (Strubell et al., 2019; Lacoste et al., 2019; Anthony et al., 2020; Henderson et al., 2020; Bender et al., 2021; Bommasani et al., 2021, §5.3). Both of these metrics capture the number (for distributed training) and type of accelerators used, while the latter models the environmental impact and also takes into account the types of energy sources used to power model training. We do not report training runtimes for two reasons: (i) they are not widely reported, and (ii) they do not capture the number of accelerators used (i.e. more accelerators could theoretically be used to decrease the training time), which likely varies greatly across model creators.

For energy cost and emissions, we use model creators’ reported numbers when available at face value. Where numbers are not reported, we approximate energy cost and emissions with the following calculation if details about the hardware used and training duration are available:

e = nGPUWGPUttrainPUE

eCO2

=

ecregion

For simplicity, we assume that the accelerators used for training are GPUs, but the above calculations are similar for other accelerators like TPUs. e is the energy used in kWh, GPU is the number of GPUs used for distributed training (necessary to train the large LMs considered in this work), WGPU is the average power draw of a single GPU in kilowatts over the course of training, and ttrain is the training time in hours. PUE or Power Usage Effectiveness (Strubell et al., 2019) represents the overhead from datacenter cooling costs as well as other energy costs beyond the GPU’s energy draw itself, and is set to 1.1 similar to previous work. eCO2 is then the estimate of carbon emissions; cregion is the carbon intensity (kgCO2 per kWh) of the datacenter in which the model was trained. We use the U.S. national average carbon intensity when the datacenter location is not available. All numbers are approximate due to underlying estimation errors and assumptions, but should be of the right order of magnitude. While others have discussed how the estimation methodology used here might be error-prone (Henderson et al., 2020; Cao et al., 2020), we do not have enough information to use a more fine-grained approach. Strubell et al. (2019), Bender et al. (2021) and Patterson et al. (2021) use similar estimation methodologies but cover a different model set than this work. We outline detailed calculations in Appendix C.7.

47https://paperswithcode.com/task/hate-speech-detection

[p. 34]

Prompt        Black-box API        Raw runtime
Output
(= denoised runtime + noise)
Prompt        Idealized runtime
Output
Dedicated hardware
(e.g., A100 GPUs)
num_prompt_tokens
num_output_tokens

Total time = F(num\_prompt\_tokens) + g \* num\_output\_tokens

Figure 22: **Inference Efficiency Metrics.** A demonstration of how we measure inference efficiency. We compute two metrics: denoised inference runtime and idealized inference runtime. F returns the runtime of encoding a prompt of given size, and g is the runtime of generating each additional output token for the given model.

For some models, like the AI21 models, we do not have enough information to make a reliable estimate. We believe model creators being transparent about details on how they trained their models would make it easier to compare models more holistically across multiple dimensions.

## Links

- Topic: [Efficiency](/topics/efficiency.md)
- Topic: [Environmental impact](/topics/environmental-impact.md)
- Parent section: [4.9 Efficiency](/papers/helm/4-9-efficiency.md)
- Previous section: [4.9 Efficiency](/papers/helm/4-9-efficiency.md)
- Next section: [4.9.2 Inference efficiency](/papers/helm/4-9-2-inference-efficiency.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)

---
type: Paper Section
title: "C.7 Efficiency (part 1 of 2)"
description: "HELM, C General metrics › C.7 Efficiency (part 1 of 2), pp. 137–139."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["C General metrics", "C.7 Efficiency"]
pages: [137, 139]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=137"
    title: "Holistic Evaluation of Language Models, pp. 137–139"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# C.7 Efficiency (part 1 of 2)

*Holistic Evaluation of Language Models › C General metrics › C.7 Efficiency · pp. 137–139*

[p. 137]

In this section, we show in-depth calculations for training efficiency metrics for the subset of models with enough public information to make estimates.

**GPT-J (6B).** GPT-J (6B) was trained using 256 TPU v3 cores, or a single pod slice in europe-west4-a for five weeks of real time. We assume an average TPU power draw of 283W (Patterson et al., 2021) per chip with two cores per chip. Thus, we have 128 chips running at 283W for five weeks for a total of 33.5 MWh. europe-west4-a has a carbon intensity of 410 gCO2 per kWh. We also assume a PUE scaling of 1.1 in the above calculation to align with other figures. Recall that the PUE is the Power Usage Effectiveness and represents the overhead from datacenter cooling costs as well as other energy costs beyond the GPU’s energy draw itself. We find a total carbon output of 13.8 metric tons of CO2. This calculation is as follows:

35 days × 24 hours × 256 TPU v3 Cores

×.283 kW / Chip × 1 Chip / 2 cores = 33.5 MWh

×410 gCO2 per kWh × 1.1PUE ≈ 13.8 mtCO2

**GPT-NeoX (20B).** Metrics for GPT-NeoX (20B) were provided by the authors (Black et al., 2022). The authors report 66.2 MWh of energy usage and 35 metric tons of CO2. We note that authors suggest that this number includes training, scaling, testing, and evaluation. For the training process the authors estimate 31.7 metric tons of CO2 and roughly 60.1 MWh. For fairness and since we were only able to identify information from other models on training, we instead rely on this latter number.

**OpenAI models.** For OpenAI models that are not in the Instruct series, we rely on estimates from Patterson et al. (2021) and Brown et al. (2020). In particular, Patterson et al. (2021) explicitly reports estimates for davinci (175B); for other model variants, we scale the number of floating-point operations by the size of the model, using formulas from past work as seen in Table 9.

97https://cloud.google.com/tpu/docs/system-architecture-tpu-vm.

[p. 138]

| Model | Energy (MWh) | mtCO2 |
| --- | --- | --- |
| ada (350M) | 2.6 | 1.1 |
| babbage (1.3B) | 9.8 | 4.2 |
| curie (6.7B) | 49.2 | 21.1 |
| davinci (175B) | 1287.1 | 552.2 |

Table 9: Time of computation in days for davinci (175B) is estimated assuming 10,000 V100 GPUs at 24.6 TeraFLOPS/sec each. We assume an energy of 330 W average power draw (Patterson et al., 2021) times 10,000 GPUs for one day for 79.2 MWh of energy used per day plus PUE scaling of 1.1 for 87.12 MWh per day. We assume a carbon intensity of 429 gCO2 per kWh. Metrics for models besides davinci (175B) are estimated from davinci (175B).

**TNLG v2 (530B).** For TNLG v2 (530B), we assume the 560 8-A100 servers used for training were run in California for an estimated 36 days. For all A100 GPUs, we assume a TDP of 400W which corresponds to reported specifications for the DGX-A100 system and has been shown in benchmarks to reach this limit (Špet’ko et al., 2021). This results in 896 kW per hour of power draw, plus a PUE scaling of 1.1, yielding 1703.1 MWh or 405.3 mtCO2 at the California average carbon intensity of 0.238 kg Co2/kWh. The reduction in emitted CO2 compared to davinci (175B) is due to the lower carbon intensity in California and the efficiency improvements of A100 GPUs over V100s.

×.4 kW TDP × 1.1 PUE ≈ 1703.1 MWh

×238 gCO2 per kWh ≈ 405.3 mtCO2

**OPT-175B.** For OPT-175B (Zhang et al., 2022) the model uses 992 GPUs for 33 days on Azure 80GB A100s in us-east-2. We assume the same TDP as above of 400W. While the authors use the calculator of Lacoste et al. (2019), we note that this calculation does not take into account the PUE multiplier and uses a different TDP value for A100 chipsets. Both are estimates and should be considered with respect to all the caveats that come from estimation. For parity with other calculations here, we modify the calculation as follows.

×.4 kW TDP × 1.1 PUE ≈ 345.7 MWh

×367.8 gCO2 per kWh ≈ 127.2 mtCO2

**OPT-66B.** For the 66B parameter model, from the logbook we determined that 512 GPUs were used. We assume that they are also Azure 80GB A100s in East US 2. The logbook also states that 27% took ∼ 9 days to complete which implies a total completion time of ∼ 33 days. As such, we use the following calculation:

×.4 kW TDP × 1.1 PUE ≈ 178.4 MWh

×367.8 gCO2 per kWh ≈ 65.6 mtCO2

**YALM.** For YALM it took 65 days to train the model on 800 A100s. Given that the model was trained by Yandex and A100s can only be launched in the ru-central1-a availability zone, we assume a carbon

98Trained on the Selene supercomputer located in CA: [https://blogs.nvidia.com/blog/2020/12/18/nvidia-selene-busy/](https://blogs.nvidia.com/blog/2020/12/18/nvidia-selene-busy/).

99https://raw.githubusercontent.com/facebookresearch/metaseq/main/projects/OPT/chronicles/OPT\_Baselines\_ Logbook.pdf.

100https://cloud.yandex.com/en/docs/compute/concepts/gpus.

[p. 139]

intensity of 357 gCO2 per kWh.

×.4 kW TDP × 1.1 PUE ≈ 549.1 MWh ×357 gCO2 per kWh ≈ 196.0 mtCO2

## Links

- Topic: [Efficiency](/topics/efficiency.md)
- Continues in: [C.7 Efficiency (part 2)](/papers/helm/c-7-efficiency-part-2.md)
- Previous section: [C.6 Toxicity](/papers/helm/c-6-toxicity.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)

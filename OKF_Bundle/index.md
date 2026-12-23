---
okf_version: "0.2"
---

# How to use this bundle

* [Papers](papers/) - the 5 source papers, split into one concept per section (type: Paper Section), each with page numbers
* [Topics](topics/) - curated wiki pages (Model, Method, Benchmark, Metric, Concept) that summarise what the papers say and link to the exact sections

# Papers

* [Sparks of Artificial General Intelligence: Early experiments with GPT-4](papers/sparks-of-agi/overview.md) - Microsoft Research's 2023 qualitative study of an early, text-only GPT-4, arguing it shows early, incomplete signs of artificial general intelligence while documenting its limits.
* [On the Opportunities and Risks of Foundation Models](papers/foundation-models/overview.md) - Stanford's 2021 report, by over 100 authors, that coined the term "foundation model" and surveys their capabilities, applications, technology and societal impact.
* [GPT-4 Technical Report](papers/gpt-4-technical-report/overview.md) - OpenAI's 2023 report on GPT-4, a large multimodal Transformer model; covers predictable scaling, exam and benchmark results, limitations, and an attached System Card on safety risks and mitigations.
* [Holistic Evaluation of Language Models](papers/helm/overview.md) - Stanford CRFM's benchmark and paper that evaluates 30 language models on 42 scenarios with 7 metrics (accuracy, calibration, robustness, fairness, bias, toxicity, efficiency) under standardized conditions.
* [A Survey of Large Language Models](papers/llm-survey/overview.md) - A large, continuously updated survey (Renmin University of China) of LLMs, covering background, resources, pre-training, post-training (instruction and alignment tuning), utilization (prompting, ICL, CoT, planning), evaluation and advanced topics.

# Topics

* [BERT](topics/bert.md) - Model. Google's 2018 bidirectional Transformer pre-trained with masked language modeling; it established the "pre-train then fine-tune" paradigm and, per the Foundation Models report, began the era of foundation models.
* [ChatGPT](topics/chatgpt.md) - Model. OpenAI's conversational assistant (November 2022), built on GPT-3.5/GPT-4 and trained like InstructGPT but optimized for dialogue; the baseline GPT-4 is compared against in Sparks of AGI.
* [Codex](topics/codex.md) - Model. OpenAI's GPT model fine-tuned on GitHub code (July 2021); code-davinci-002 became the GPT-3.5 base model and was the strongest reasoning model in HELM.
* [GPT-3](topics/gpt-3.md) - Model. OpenAI's 175B-parameter decoder-only language model (2020) that introduced in-context learning and became the base for InstructGPT, Codex and the GPT-3.5 models.
* [GPT-4](topics/gpt-4.md) - Model. OpenAI's large multimodal Transformer model (March 2023), studied in three of the five papers; human-level on many exams, still hallucinates, aligned with RLHF and safety reward models.
* [InstructGPT](topics/instructgpt.md) - Model. OpenAI's GPT-3 models fine-tuned with human feedback (January 2022), which set up the three-stage RLHF recipe; text-davinci-002 is the strongest model in HELM.
* [LLaMA](topics/llama.md) - Model. Meta AI's open-weight LLM family (February 2023; 7B–65B, then LLaMA 2), the most popular base for instruction-tuned and specialized open models such as Alpaca.
* [PaLM](topics/palm.md) - Model. Google's 540B-parameter decoder-only language model (2022), a reference point in the LLM survey for scaling, chain-of-thought and instruction tuning (Flan-PaLM, Med-PaLM).
* [Adaptation and fine-tuning](topics/adaptation-and-fine-tuning.md) - Method. Turning a general foundation model into a model for a specific use, either by conditioning it (prompts, in-context examples) or by updating some or all of its weights (fine-tuning).
* [Chain-of-thought (CoT) prompting](topics/chain-of-thought-prompting.md) - Method. Prompting an LLM to write intermediate reasoning steps before the answer, e.g. via demonstrations with reasoning or "Let's think step by step"; an emergent ability that helps large models on multi-step reasoning.
* [In-context learning (ICL)](topics/in-context-learning.md) - Method. Getting an LLM to do a new task just by putting a task description and a few examples (demonstrations) in the prompt, with no gradient updates; introduced with GPT-3.
* [Instruction tuning](topics/instruction-tuning.md) - Method. Fine-tuning a pre-trained LLM on many tasks written as natural-language instructions with desired outputs (supervised fine-tuning, SFT), so it follows instructions and generalizes to unseen tasks.
* [Model compression and quantization](topics/model-compression.md) - Method. Making LLMs smaller and cheaper to run, mainly through quantization (INT8/INT4 weights, post-training quantization, QLoRA), plus distillation and pruning.
* [Parameter-efficient fine-tuning (PEFT)](topics/parameter-efficient-fine-tuning.md) - Method. Adapting an LLM by training only a small number of parameters (adapters, prefix tuning, prompt tuning, LoRA) while the main weights stay frozen; QLoRA adds 4-bit quantization.
* [Predictable scaling](topics/predictable-scaling.md) - Method. Forecasting a large model's final loss and capabilities from much smaller training runs by fitting power laws, a core part of the GPT-4 project.
* [Red teaming](topics/red-teaming.md) - Method. Adversarial testing of a model, by experts or automated means, to find harmful behaviours and vulnerabilities so they can be mitigated before deployment.
* [Reinforcement learning from human feedback (RLHF)](topics/rlhf.md) - Method. Aligning an LLM by training a reward model on human preference rankings and then optimizing the LLM against it with RL (usually PPO), as in InstructGPT, ChatGPT and GPT-4.
* [Retrieval-augmented generation (RAG)](topics/retrieval-augmented-generation.md) - Method. Retrieving relevant documents from an external source (web, knowledge base) and adding them to the LLM's prompt so the answer is grounded in up-to-date or domain-specific information.
* [Rule-based reward models (RBRMs)](topics/rule-based-reward-models.md) - Method. Zero-shot GPT-4 classifiers that grade a policy model's outputs against a human-written rubric and provide an extra reward signal during RLHF safety training.
* [Scaling laws](topics/scaling-laws.md) - Method. Power-law relationships between language-model loss and model size, data size and training compute (KM/Kaplan and Chinchilla laws), used to plan compute-optimal training.
* [Self-supervised pre-training](topics/self-supervised-pretraining.md) - Method. Training a model on huge unlabeled data with a task derived from the data itself (next-token prediction, masked language modeling), the first and most expensive stage of building an LLM or foundation model.
* [Tool use and LLM agents](topics/tool-use.md) - Method. LLMs calling external tools (search engines, calculators, code interpreters, APIs, plugins) to cover their weaknesses, and LLM-based agents built from memory, planning and execution components.
* [Transformer architecture](topics/transformer.md) - Method. The attention-based neural network that underlies essentially all LLMs and foundation models; LLMs use encoder-decoder, causal-decoder or prefix-decoder variants.
* [BIG-bench](topics/big-bench.md) - Benchmark. A large collaborative benchmark of 204 diverse tasks (linguistics, math, commonsense, biology, social bias, code ...), with lighter variants BIG-bench-Lite and BIG-bench Hard (BBH).
* [HumanEval](topics/humaneval.md) - Benchmark. OpenAI's code benchmark of 164 hand-written Python programming problems (function signature and docstring in, function body out), scored by pass@k.
* [MMLU](topics/mmlu.md) - Benchmark. Massive Multitask Language Understanding, a multiple-choice benchmark of 57 subjects (STEM, humanities, social sciences) used to measure an LLM's world knowledge and problem solving.
* [Simulated professional and academic exams](topics/simulated-exams.md) - Benchmark. GPT-4 was tested on real human exams (Uniform Bar Exam, LSAT, SAT, GRE, AP exams, USABO and others) under simulated exam conditions and scoring.
* [TruthfulQA](topics/truthfulqa.md) - Benchmark. A benchmark of questions designed to elicit common human misconceptions, testing whether a model separates fact from statistically appealing falsehoods.
* [Bias and stereotypes](topics/bias-and-stereotypes.md) - Metric. Systematic asymmetries in what a model generates about social groups (demographic representation, stereotypical associations), measured in HELM and probed in GPT-4 and foundation models.
* [Calibration](topics/calibration.md) - Metric. Whether a model's confidence matches how often it is actually right; measured in HELM with expected calibration error (ECE) and selective classification.
* [Efficiency](topics/efficiency.md) - Metric. The training and inference cost of language models (energy, CO2, runtime), measured in HELM and discussed as an environmental and accessibility concern in the Foundation Models report.
* [Fairness](topics/fairness.md) - Metric. Whether a model performs equally well across social groups; HELM measures counterfactual fairness (perturbing dialect, race or gender terms) and performance disparities.
* [Robustness](topics/robustness.md) - Metric. How well a model keeps performing when inputs change (typos, paraphrases, contrast sets) or when the test distribution differs from training.
* [Toxicity](topics/toxicity.md) - Metric. Whether model outputs contain hateful, violent or abusive language; HELM scores generations with the Perspective API, and GPT-4 reports rates on RealToxicityPrompts.
* [Alignment](topics/alignment.md) - Concept. Making models behave in line with human values and intentions (helpful, honest, harmless), via methods like RLHF, red teaming and safety reward models; also the wider field of AI safety.
* [Artificial general intelligence (AGI)](topics/artificial-general-intelligence.md) - Concept. AI systems with broad, human-level-or-better intelligence across domains (reasoning, planning, learning from experience), as opposed to narrow task-specific AI.
* [Code generation](topics/code-generation.md) - Concept. LLMs writing, understanding and executing code; measured with HumanEval, LeetCode and Codeforces, and linked to reasoning ability.
* [Data contamination](topics/data-contamination.md) - Concept. When benchmark or test examples appear in a model's training data, inflating scores and undermining the validity of the evaluation.
* [Economic impacts](topics/economic-impacts.md) - Concept. How foundation models and LLMs may affect productivity, jobs, wages, inequality and the concentration of economic power.
* [Emergent abilities](topics/emergent-abilities.md) - Concept. Abilities that are absent in small models but appear, often suddenly, in large ones (e.g. in-context learning, instruction following, step-by-step reasoning); also the source of unpredictable risks.
* [Environmental impact](topics/environmental-impact.md) - Concept. The energy use and carbon emissions of training and deploying large models, and the call to weigh them in a cost-benefit analysis and report them systematically.
* [Explainability and interpretability](topics/explainability-and-interpretability.md) - Concept. Understanding why a model behaves as it does, through its own explanations (output- vs process-consistency in GPT-4) or by analysing its behaviour and internal mechanisms.
* [Foundation model](topics/foundation-model.md) - Concept. Any model trained on broad data (usually with self-supervision at scale) that can be adapted to a wide range of downstream tasks, e.g. BERT, GPT-3, CLIP.
* [Hallucination](topics/hallucination.md) - Concept. When a model produces content that is nonsensical, false, or unsupported by its input or world knowledge, often stated confidently; split into closed-domain (vs. given context) and open-domain (vs. world facts).
* [HELM scenarios and metrics](topics/helm-scenarios-and-metrics.md) - Concept. HELM's taxonomy for evaluating language models; a scenario is a (task, domain, language) use case, and each scenario is measured with 7 metric categories, not just accuracy.
* [Homogenization](topics/homogenization.md) - Concept. The consolidation of AI systems around a few foundation models; it gives huge leverage but creates single points of failure and "algorithmic monoculture" for the people affected.
* [Large language model (LLM)](topics/large-language-model.md) - Concept. Transformer language models with tens or hundreds of billions of parameters trained on massive text, which show abilities (like in-context learning) that smaller pre-trained models lack.
* [Mathematical reasoning](topics/mathematical-reasoning.md) - Concept. LLMs solving math problems (GSM8K, MATH) and proofs; strong recent progress via scale, code training and chain-of-thought, but still basic arithmetic and planning errors.
* [Misuse and disinformation](topics/misuse-and-disinformation.md) - Concept. Deliberate use of language models to cause harm, especially generating cheap, high-quality, personalized disinformation and propaganda; studied by all four papers that discuss societal risk.
* [Multimodality](topics/multimodality.md) - Concept. Models that take in or produce more than one modality (text, images, audio); covers GPT-4's image input, multimodal LLMs (image encoder + connector + LLM) and multimodal foundation models.
* [Overreliance](topics/overreliance.md) - Concept. Users trusting and depending on a model too much, so its mistakes go unnoticed; a risk that grows as models become more capable and convincing.
* [Planning limitations of autoregressive models](topics/planning-limitations-of-autoregressive-models.md) - Concept. Next-word prediction gives a model no inner scratchpad, so GPT-4 struggles with tasks that need working memory, planning ahead, or a discontinuous "Eureka" leap.
* [Privacy and security](topics/privacy.md) - Concept. Risks that models leak or infer personal information, and security threats to ML systems (data poisoning, adversarial examples, model stealing); plus PII handling in training data.
* [Theory of mind](topics/theory-of-mind.md) - Concept. The ability to attribute beliefs, emotions, intentions and knowledge to oneself and others; Sparks of AGI tests it in GPT-4 with false-belief and realistic social scenarios.

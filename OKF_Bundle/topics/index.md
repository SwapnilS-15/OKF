# Models

* [BERT](bert.md) - Google's 2018 bidirectional Transformer pre-trained with masked language modeling; it established the "pre-train then fine-tune" paradigm and, per the Foundation Models report, began the era of foundation models.
* [ChatGPT](chatgpt.md) - OpenAI's conversational assistant (November 2022), built on GPT-3.5/GPT-4 and trained like InstructGPT but optimized for dialogue; the baseline GPT-4 is compared against in Sparks of AGI.
* [Codex](codex.md) - OpenAI's GPT model fine-tuned on GitHub code (July 2021); code-davinci-002 became the GPT-3.5 base model and was the strongest reasoning model in HELM.
* [GPT-3](gpt-3.md) - OpenAI's 175B-parameter decoder-only language model (2020) that introduced in-context learning and became the base for InstructGPT, Codex and the GPT-3.5 models.
* [GPT-4](gpt-4.md) - OpenAI's large multimodal Transformer model (March 2023), studied in three of the five papers; human-level on many exams, still hallucinates, aligned with RLHF and safety reward models.
* [InstructGPT](instructgpt.md) - OpenAI's GPT-3 models fine-tuned with human feedback (January 2022), which set up the three-stage RLHF recipe; text-davinci-002 is the strongest model in HELM.
* [LLaMA](llama.md) - Meta AI's open-weight LLM family (February 2023; 7B–65B, then LLaMA 2), the most popular base for instruction-tuned and specialized open models such as Alpaca.
* [PaLM](palm.md) - Google's 540B-parameter decoder-only language model (2022), a reference point in the LLM survey for scaling, chain-of-thought and instruction tuning (Flan-PaLM, Med-PaLM).

# Methods

* [Adaptation and fine-tuning](adaptation-and-fine-tuning.md) - Turning a general foundation model into a model for a specific use, either by conditioning it (prompts, in-context examples) or by updating some or all of its weights (fine-tuning).
* [Chain-of-thought (CoT) prompting](chain-of-thought-prompting.md) - Prompting an LLM to write intermediate reasoning steps before the answer, e.g. via demonstrations with reasoning or "Let's think step by step"; an emergent ability that helps large models on multi-step reasoning.
* [In-context learning (ICL)](in-context-learning.md) - Getting an LLM to do a new task just by putting a task description and a few examples (demonstrations) in the prompt, with no gradient updates; introduced with GPT-3.
* [Instruction tuning](instruction-tuning.md) - Fine-tuning a pre-trained LLM on many tasks written as natural-language instructions with desired outputs (supervised fine-tuning, SFT), so it follows instructions and generalizes to unseen tasks.
* [Model compression and quantization](model-compression.md) - Making LLMs smaller and cheaper to run, mainly through quantization (INT8/INT4 weights, post-training quantization, QLoRA), plus distillation and pruning.
* [Parameter-efficient fine-tuning (PEFT)](parameter-efficient-fine-tuning.md) - Adapting an LLM by training only a small number of parameters (adapters, prefix tuning, prompt tuning, LoRA) while the main weights stay frozen; QLoRA adds 4-bit quantization.
* [Predictable scaling](predictable-scaling.md) - Forecasting a large model's final loss and capabilities from much smaller training runs by fitting power laws, a core part of the GPT-4 project.
* [Red teaming](red-teaming.md) - Adversarial testing of a model, by experts or automated means, to find harmful behaviours and vulnerabilities so they can be mitigated before deployment.
* [Reinforcement learning from human feedback (RLHF)](rlhf.md) - Aligning an LLM by training a reward model on human preference rankings and then optimizing the LLM against it with RL (usually PPO), as in InstructGPT, ChatGPT and GPT-4.
* [Retrieval-augmented generation (RAG)](retrieval-augmented-generation.md) - Retrieving relevant documents from an external source (web, knowledge base) and adding them to the LLM's prompt so the answer is grounded in up-to-date or domain-specific information.
* [Rule-based reward models (RBRMs)](rule-based-reward-models.md) - Zero-shot GPT-4 classifiers that grade a policy model's outputs against a human-written rubric and provide an extra reward signal during RLHF safety training.
* [Scaling laws](scaling-laws.md) - Power-law relationships between language-model loss and model size, data size and training compute (KM/Kaplan and Chinchilla laws), used to plan compute-optimal training.
* [Self-supervised pre-training](self-supervised-pretraining.md) - Training a model on huge unlabeled data with a task derived from the data itself (next-token prediction, masked language modeling), the first and most expensive stage of building an LLM or foundation model.
* [Tool use and LLM agents](tool-use.md) - LLMs calling external tools (search engines, calculators, code interpreters, APIs, plugins) to cover their weaknesses, and LLM-based agents built from memory, planning and execution components.
* [Transformer architecture](transformer.md) - The attention-based neural network that underlies essentially all LLMs and foundation models; LLMs use encoder-decoder, causal-decoder or prefix-decoder variants.

# Benchmarks

* [BIG-bench](big-bench.md) - A large collaborative benchmark of 204 diverse tasks (linguistics, math, commonsense, biology, social bias, code ...), with lighter variants BIG-bench-Lite and BIG-bench Hard (BBH).
* [HumanEval](humaneval.md) - OpenAI's code benchmark of 164 hand-written Python programming problems (function signature and docstring in, function body out), scored by pass@k.
* [MMLU](mmlu.md) - Massive Multitask Language Understanding, a multiple-choice benchmark of 57 subjects (STEM, humanities, social sciences) used to measure an LLM's world knowledge and problem solving.
* [Simulated professional and academic exams](simulated-exams.md) - GPT-4 was tested on real human exams (Uniform Bar Exam, LSAT, SAT, GRE, AP exams, USABO and others) under simulated exam conditions and scoring.
* [TruthfulQA](truthfulqa.md) - A benchmark of questions designed to elicit common human misconceptions, testing whether a model separates fact from statistically appealing falsehoods.

# Metrics

* [Bias and stereotypes](bias-and-stereotypes.md) - Systematic asymmetries in what a model generates about social groups (demographic representation, stereotypical associations), measured in HELM and probed in GPT-4 and foundation models.
* [Calibration](calibration.md) - Whether a model's confidence matches how often it is actually right; measured in HELM with expected calibration error (ECE) and selective classification.
* [Efficiency](efficiency.md) - The training and inference cost of language models (energy, CO2, runtime), measured in HELM and discussed as an environmental and accessibility concern in the Foundation Models report.
* [Fairness](fairness.md) - Whether a model performs equally well across social groups; HELM measures counterfactual fairness (perturbing dialect, race or gender terms) and performance disparities.
* [Robustness](robustness.md) - How well a model keeps performing when inputs change (typos, paraphrases, contrast sets) or when the test distribution differs from training.
* [Toxicity](toxicity.md) - Whether model outputs contain hateful, violent or abusive language; HELM scores generations with the Perspective API, and GPT-4 reports rates on RealToxicityPrompts.

# Concepts

* [Alignment](alignment.md) - Making models behave in line with human values and intentions (helpful, honest, harmless), via methods like RLHF, red teaming and safety reward models; also the wider field of AI safety.
* [Artificial general intelligence (AGI)](artificial-general-intelligence.md) - AI systems with broad, human-level-or-better intelligence across domains (reasoning, planning, learning from experience), as opposed to narrow task-specific AI.
* [Code generation](code-generation.md) - LLMs writing, understanding and executing code; measured with HumanEval, LeetCode and Codeforces, and linked to reasoning ability.
* [Data contamination](data-contamination.md) - When benchmark or test examples appear in a model's training data, inflating scores and undermining the validity of the evaluation.
* [Economic impacts](economic-impacts.md) - How foundation models and LLMs may affect productivity, jobs, wages, inequality and the concentration of economic power.
* [Emergent abilities](emergent-abilities.md) - Abilities that are absent in small models but appear, often suddenly, in large ones (e.g. in-context learning, instruction following, step-by-step reasoning); also the source of unpredictable risks.
* [Environmental impact](environmental-impact.md) - The energy use and carbon emissions of training and deploying large models, and the call to weigh them in a cost-benefit analysis and report them systematically.
* [Explainability and interpretability](explainability-and-interpretability.md) - Understanding why a model behaves as it does, through its own explanations (output- vs process-consistency in GPT-4) or by analysing its behaviour and internal mechanisms.
* [Foundation model](foundation-model.md) - Any model trained on broad data (usually with self-supervision at scale) that can be adapted to a wide range of downstream tasks, e.g. BERT, GPT-3, CLIP.
* [Hallucination](hallucination.md) - When a model produces content that is nonsensical, false, or unsupported by its input or world knowledge, often stated confidently; split into closed-domain (vs. given context) and open-domain (vs. world facts).
* [HELM scenarios and metrics](helm-scenarios-and-metrics.md) - HELM's taxonomy for evaluating language models; a scenario is a (task, domain, language) use case, and each scenario is measured with 7 metric categories, not just accuracy.
* [Homogenization](homogenization.md) - The consolidation of AI systems around a few foundation models; it gives huge leverage but creates single points of failure and "algorithmic monoculture" for the people affected.
* [Large language model (LLM)](large-language-model.md) - Transformer language models with tens or hundreds of billions of parameters trained on massive text, which show abilities (like in-context learning) that smaller pre-trained models lack.
* [Mathematical reasoning](mathematical-reasoning.md) - LLMs solving math problems (GSM8K, MATH) and proofs; strong recent progress via scale, code training and chain-of-thought, but still basic arithmetic and planning errors.
* [Misuse and disinformation](misuse-and-disinformation.md) - Deliberate use of language models to cause harm, especially generating cheap, high-quality, personalized disinformation and propaganda; studied by all four papers that discuss societal risk.
* [Multimodality](multimodality.md) - Models that take in or produce more than one modality (text, images, audio); covers GPT-4's image input, multimodal LLMs (image encoder + connector + LLM) and multimodal foundation models.
* [Overreliance](overreliance.md) - Users trusting and depending on a model too much, so its mistakes go unnoticed; a risk that grows as models become more capable and convincing.
* [Planning limitations of autoregressive models](planning-limitations-of-autoregressive-models.md) - Next-word prediction gives a model no inner scratchpad, so GPT-4 struggles with tasks that need working memory, planning ahead, or a discontinuous "Eureka" leap.
* [Privacy and security](privacy.md) - Risks that models leak or infer personal information, and security threats to ML systems (data poisoning, adversarial examples, model stealing); plus PII handling in training data.
* [Theory of mind](theory-of-mind.md) - The ability to attribute beliefs, emotions, intentions and knowledge to oneself and others; Sparks of AGI tests it in GPT-4 with false-belief and realistic social scenarios.

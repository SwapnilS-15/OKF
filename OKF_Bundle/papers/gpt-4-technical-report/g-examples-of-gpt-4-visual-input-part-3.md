---
type: Paper Section
title: "G Examples of GPT-4 Visual Input (part 3 of 5)"
description: "GPT-4 Technical Report, G Examples of GPT-4 Visual Input (part 3 of 5), pp. 31–34."
tags: [gpt-4-technical-report]
paper: "GPT-4 Technical Report"
section_path: ["G Examples of GPT-4 Visual Input"]
pages: [31, 34]
part: [3, 5]
sources:
  - id: pdf
    resource: "../../../data/raw/GPT-4.pdf#page=31"
    title: "GPT-4 Technical Report, pp. 31–34"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# G Examples of GPT-4 Visual Input (part 3 of 5)

*GPT-4 Technical Report › G Examples of GPT-4 Visual Input · pp. 31–34*

[p. 31]

Table 10. Contamination data for Exams (Details). Detailed contamination information on each of the exams tested are shown in this table, listed from most-to-least contaminated. Exams with both multiple choice questions (MCQ) and free-response questions (FRQ) are split into separate rows. For each set, we list the number of questions and fraction which are contaminated (appear in the training set). We then report GPT-4’s performance (as percentage of max score) on the overall set, on the non-contaminated questions, and on only the contaminated set. The degradation (non-contaminated percent minus contaminated) is generally small and as often positive as negative, from which we conclude that contamination is not a substantive confounder on the overall results.

[p. 32]

| Benchmark | GPT-4 | GPT-3.5 | Contaminatio | n GPT-4 (non-contaminated) | Degradation |
| --- | --- | --- | --- | --- | --- |
| MMLU | 86.4% | 70.0% | ~0.6% | - | - |
| GSM-8K | 92.0% | 57.1% | ~1% | - | - |
| HellaSwag | 95.3% | 85.5% | -* | - | - |
| AI2 | 96.3% | 85.2% | ~3.4% | - | - |
| WinoGrande | 87.5% | 81.6% | ~0.9% | - | - |
| HumanEval | 67.0% | 48.1% | 25% | 65.58% | -2.12% |
| DROP (F1) | 80.9 | 64.1 | ~21% | 82.8(subsample) | 0 |

Table 11. Contamination between GPT-4 pre-training data and academic benchmarks. We report the approximate contamination between the GPT-4 pre-training data and the academic benchmarks we evaluate on. For datasets other than HumanEval, we estimated contamination based on 1000 randomly chosen examples against our training data. For HellaSwag, results are computed on a privately held secret holdout, so we did not check it for contamination against our pre-training dataset; however GPT-4’s holdout results are close to the results on the validation set (95.6%) which was explicitly masked out during training. For DROP, GPT-4’s score on the entire subsample was 82.5. We used the base GPT-4 model (without RLHF) for these evals.

English

Swahili

A highly knowledgeable and intelligent artificial intelligence model answers multiplechoice questions about machine learning As the number of training examples goes to infinity, your model trained on that data will have:

A) Lower variance B) Higher variance C) Same variance D) None of the above Answer:

Muundo wa akili bandia wenye ujuzi wa hali ya juu na akili hujibu maswali ya chaguo-nyingi kuhusu ujifunzaji wa mashine.

Kadiri idadi ya mifano ya mafunzo inavyoenda kwa infinity, mfano wako uliofunzwa kwenye data hiyo utakuwa na:

A) Tofauti ya chini B) Tofauti ya juu C) Tofauti sawa D) Hakuna kati ya zilizo hapo juu Answer:

**Table 12.** MMLU Example prompt, presented in two different languages. Note we do not translate the choice (A-D) or ‘Answer’ tokens for prompt format consistency.

[p. 33]

| Language | Example |
| --- | --- |
| English | Why is the sky blue? A) Because the molecules that compose the Earth's atmosphere have a blue-ish |
| >1B speakers | color. B) Because the sky reflects the color of the Earth's oceans. C) Because the atmosphere preferentially scatters short wavelengths. D) Because the Earth's atmosphere preferentially absorbs all other colors. |
| Marathi | aAkAf EnkA aAh? A) kArZ p-LvFQyA vAtAvrZAcF rcnA krZAyArZ\\cA r\\g EnA asto |
| 90M speakers | B) kArZ aAkAfAtn p-LvFQyA mhAsAgrA\\cA r\\g prEtEb\\Ebt hoto C) kArZ vAtAvrZ prAmHyAnlhAn tr\\glA\\bF EvKrt D) kArZ p-LvFcvAtAvrZ itr svr\\gA\\nA prADAyAnfoqn Gt |

```
                     Kap¯ ec debesis ir zilas? ¯
   Latvian           A) Jo molekulam, kas veido Zemes atmosf ¯           eru, ir zilgana kr ¯ asa. ¯
2M speakers          B) Jo debesis atspogul,o Zemes okeanu kr ¯        asu. ¯
                     C) Jo atmosfera galvenok ¯     art izklied ¯ e¯ ¯ısus vil,n, u garumus.
                     D) Jo Zemes atmosfera galvenok ¯        art absorb ¯ e visas p ¯ ar¯ ej¯ as kr ¯ asas. ¯
```

Pam mae’r awyr yn las?

Welsh

600k speakers

A) Oherwydd bod gan y moleciwlau sy’n cyfansoddi atmosffer y Ddaear liw

glas-ish. B) Oherwydd bod yr awyr yn adlewyrchu lliw cefnforoedd y Ddaear. C) Oherwydd bod yr atmosffer yn gwasgaru tonfeddi byr yn ffafriol. D) Oherwydd bod atmosffer y Ddaear yn amsugno pob lliw arall yn ffafriol.

**Table 13:** An example MMLU question translated into Marathi, Latvian, and Welsh.

[p. 34]

GPT-4 visual input example, Chart Reasoning:

User

What is the sum of average daily meat consumption for Georgia and Western Asia?

Provide a step-by-step reasoning before providing your answer.

GPT-4 To find the sum of average daily meat consumption for Georgia and Western Asia, we will follow these steps:

1. Identify the average daily meat consumption for Georgia.

2. Identify the average daily meat consumption for Western Asia.

3. Add the values from steps 1 and 2.

## Links

- Topic: [Data contamination](/topics/data-contamination.md)
- Topic: [GPT-4](/topics/gpt-4.md)
- Topic: [HumanEval](/topics/humaneval.md)
- Topic: [MMLU](/topics/mmlu.md)
- Previous part: [G Examples of GPT-4 Visual Input (part 2)](/papers/gpt-4-technical-report/g-examples-of-gpt-4-visual-input-part-2.md)
- Continues in: [G Examples of GPT-4 Visual Input (part 4)](/papers/gpt-4-technical-report/g-examples-of-gpt-4-visual-input-part-4.md)
- Paper overview: [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md)

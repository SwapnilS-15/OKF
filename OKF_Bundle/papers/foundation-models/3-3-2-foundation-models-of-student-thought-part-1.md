---
type: Paper Section
title: "3.3.2 Foundation models of student thought. (part 1 of 2)"
description: "Foundation Models report, 3 APPLICATIONS › 3.3 Education › 3.3.2 Foundation models of student thought. (part 1 of 2), p. 70."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["3 APPLICATIONS", "3.3 Education", "3.3.2 Foundation models of student thought."]
pages: [70, 70]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=70"
    title: "On the Opportunities and Risks of Foundation Models, p. 70"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.3.2 Foundation models of student thought. (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 3 APPLICATIONS › 3.3 Education › 3.3.2 Foundation models of student thought. · p. 70*

[p. 70]

When building AI tools for inclusive, and joyful education, there are many tasks where foundation models could be useful. Many of those tasks require us to first understand the learners whom we are trying to help, especially in the context of open ended work.

What would it take for a foundation model to be able to reason about student understanding? It is easy to imagine a foundation model which has been adapted to answer a math question correctly, but it is less clear how to build a model that can diagnose mistakes in student understanding based on the student’s answers. To explore this theme, we consider the case study of providing feedback to students who are working on open-ended tasks such as writing a short paragraph, drawing a physics diagram, or writing code. This “feedback challenge” exemplifies how foundation models can be helpful off-the-shelf for learners, and also demonstrates open areas for foundation model research.

To effectively provide feedback to students, two central capabilities are required: (1) understanding the **subject matter** of the task (e.g., physics or coding), and (2) the diagnostic ability to “**notice**": a technical term in education for inferring why a student made a mistake. For typical student interactions in a typical classroom, there is not enough data for an AI model to learn, from scratch, both of these central capabilities. Even for massive courses with millions of students, supervised algorithms barely understand the complex student reasoning behind even short, four-line programs [Malik et al. 2021]. As such, the feedback task inherently requires a transfer of understanding from external data and experience.

Foundation models, as they currently exist, are directly helpful for the first of these capabilities: understanding a specific subject matter. For example, when learning to provide feedback on short programming questions, a foundation model such as GPT-3 can efficiently understand what fluent code looks like with a few examples. Some research in this direction has already started exploring foundation models that can quickly adapt to questions in new subject matter domains [Wu et al. 2021e; Condor et al. 2021]. Similarly, foundation models could also integrate multiple modes of information such as the text of a task’s prompt, diagrams in the question, or even the content of a grading rubric provided to teaching assistants. This unified representational ability can help foundation models comprehend a subject matter through richer sources of information. As a concrete case study, many of these insights were leveraged as core components of an algorithm which was able to grade an introductory Computer Science midterm at Stanford University, with the same effectiveness as human teaching assistants [Wu et al. 2021e]. In this case, subject matter encoding was built on a foundation model that had been adapted on GitHub code and a corresponding small dataset for each question’s subject matter. In general, we can imagine leveraging various sources of data to adapt foundation models to different subject matter. For example, math adaptation could use mathematical websites or textbooks [Shen et al. 2021b] or historical student answers on platforms such as Gradescope; spoken language understanding could leverage radio archives or podcasts; and domains like creative writing could look to large digital archives like Project Gutenberg.

In contrast to subject matter, adapting a foundation model to the task of mapping observed mistakes to flaws in a student’s thought processes is much less well-explored. The ability for an instructor to “notice” the reasons behind why a student makes a specific mistake is a critical component of the feedback challenge. Imagine, for example, a student learning two digit addition who answers the question “what is 26 + 19?" with the response “315." Take a moment and try to guess why they gave that answer and what misconceptions they have.. This ability to notice could be posed as an adaptation task for foundation models (§4.3: adaptation) or perhaps even as a reasoning task (§2.4: reasoning).

45This student has made the common mistake of concatenating the results of adding the one’s digit and ten’s digit

## Links

- Continues in: [3.3.2 Foundation models of student thought. (part 2)](/papers/foundation-models/3-3-2-foundation-models-of-student-thought-part-2.md)
- Parent section: [3.3 Education](/papers/foundation-models/3-3-education-part-1.md)
- Previous section: [3.3 Education](/papers/foundation-models/3-3-education-part-2.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)

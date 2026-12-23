---
type: Paper Section
title: "6.1.2 Prompt Optimization (part 3 of 5)"
description: "LLM Survey, 6 UTILIZATION › 6.1 Prompting › 6.1.2 Prompt Optimization (part 3 of 5), pp. 47–48."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["6 UTILIZATION", "6.1 Prompting", "6.1.2 Prompt Optimization"]
pages: [47, 48]
part: [3, 5]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=47"
    title: "A Survey of Large Language Models, pp. 47–48"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6.1.2 Prompt Optimization (part 3 of 5)

*A Survey of Large Language Models › 6 UTILIZATION › 6.1 Prompting › 6.1.2 Prompt Optimization · pp. 47–48*

[p. 47]

As a representative work, Auto-Prompt [413] proposes a gradient-guided method to greedily search the optimal token for each position of the prompt, leveraging the gradient approximated by the change in the log-likelihood when replacing a prompt token with another candidate token from vocabulary. However, such a search process can be extremely expensive since it needs to evaluate each candidate token for each position of the prompt, leading to a number of additional forward passes. Therefore, an improved gradient method [458] has been proposed by transforming discrete tokens into continuous embeddings and computing

the gradient on continuous space during optimization.

• RL-based approaches. Since discrete prompts are difficult to be learned through gradient back-propagation, a number of studies propose to formulate the discrete prompt optimization as a reinforcement learning (RL) problem and leverage RL algorithms for optimization [462–465]. For example, RLPrompt [462] trains a policy network to generate desired prompts with multiple reward functions. In this approach, several effective reward stabilization strategies are also proposed to enhance the RL training efficiency. Compared to previous work that requires sufficient data

[p. 48]

the contextual information, the green text denotes the demonstrations, and the gold text denotes the prompt style.

TABLE 13: Example instructions collected from [447, 457]. The blue text denotes the task description, the red text denotes

Use the provided articles delimited by triple quotes to answer questions. If the answer cannot be found in the articles, write “I could not find an answer.”

**Articles:** “““Joao Moutinho is a Portuguese footballer who last played as a central midfielder for Premier League club Wolverhampton Wanderers and the Portugal national team.”””

**Question:** Is the following sentence plausible? ’Joao Moutinho was out at third.’

**Answer:** Let’s think step by step. Joao Moutinho is a soccer player. Being out at third is part of baseball, not soccer. So the answer is No....

<Demonstrations>

**Articles:** <insert articles, each delimited by triple quotes> **Question:** <insert question>

**Answer:**

Prepare a meta-review by answering the following questions from the reviewer comments (provided after the questions).

1. Based on the reviewer’s comments, what are the core contributions made by this manuscript?

2. What are the common strengths of this work, as mentioned by multiple reviewers?

3. What are the common weaknesses of this work, as highlighted by multiple reviewers?

4. What suggestions would you provide for improving this paper?

5. What are the missing references mentioned by the individual reviews?

**The review texts are below:** <insert three comments R1, R2, R3 from the reviewers>

**Meta-review:** <insert meta-review>

<Demonstrations>

Provide justification for your response in detail by explaining why you made the choices you actually made. A good output should be coherent, highlight major strengths/issues mentioned by multiple reviewers, be less than 400 words in length, and finally, the response should be in English only.

**The review texts are below:** <insert three comments R1, R2, R3 from the reviewers>

**Meta-review:**

```
CREATE TABLE Highschooler (
ID int primary key,
name text,
grade int
);
/*
3 example rows:
SELECT * FROM Highschooler LIMIT 3;
ID   name grade
1234   Janie  8
5678   Mary 8
9012   Mike   9
*/
Using valid SQLite, answer the following questions for the tables provided above.
Question: What is Kyle's id?
SQL: SELECT ID FROM Highschooler WHERE name="Kyle";
<Demonstrations>
Question: <insert question>
SQL:
```

for training, TEMPERA [463] proposes to edit prompts at test time by utilizing a pre-trained RL agent to sequentially edit different parts of a manually-written initial prompt. Although these methods are simple and effective, they explore a manually defined edit space (e.g., add, swap and delete) and focus on modifying the original prompt, which limits the flexibility of prompt search. In contrast, PRewrite [465] employs RL to train a prompt rewriter for generating new prompts instead of modification, which does not impose any restrictions in the prompt rewriting and offers improved flexibility in the action space.

• Edit-based approaches. For the above methods, gradientbased and RL-based tuning can be extremely computation-

## Links

- Previous part: [6.1.2 Prompt Optimization (part 2)](/papers/llm-survey/6-1-2-prompt-optimization-part-2.md)
- Continues in: [6.1.2 Prompt Optimization (part 4)](/papers/llm-survey/6-1-2-prompt-optimization-part-4.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)

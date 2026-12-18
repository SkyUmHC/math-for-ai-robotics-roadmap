# Authoring guide

How the lesson pages are written and checked. Read it before adding or changing any page under `docs/weeks/`. The reference example is [Week 3, Day 1](../weeks/week-03-linear-algebra-ii/day-1-orthogonal-projection.md); a new page should be at least as complete.

## What each week folder contains

```text
docs/weeks/week-NN-subject/
├── index.md            Week overview: why it matters, purpose, scope, examples, resources, solved practice, known gaps
├── teaching-guide.md   The week's teaching guide (teacher-facing)
├── day-1-....md        Six day pages. Days 1 to 5 are lessons; Day 6 is the checkpoint
└── ...
scripts/figures/wNN.py  Code that draws every figure of the week
scripts/verify/wNN.py   Recomputes every number the new material states
docs/assets/figures/wNN/*.svg   Figures (generated; commit them)
```

The text between `<!-- plan:start -->` and `<!-- plan:end -->` in each day page is the **plan block**: the Watch, Read, Task, Check and Keep lines of the roadmap. It is the source for the PDF and Word editions and is locked by a hash in `scripts/plan_blocks.json`. Do not edit it in a lesson change. If you find an error in it, fix it deliberately and run `make plan-lock`.

## Day page (Days 1 to 5)

The headings, in this order, are checked by `scripts/check_lessons.py`.

| Part | Content |
|---|---|
| `# Day N: Title` | Exactly the title used in the roadmap |
| `**Today's question.**` | One sentence |
| `**By the end of today you can:**` | Three to five outcomes, each a verb plus something a student can show on paper |
| `**You need.**` | The earlier days and weeks used, by name |
| `## Study notes` | The written lesson (see below) |
| `## Today's work` | Followed directly by the plan block |
| `## Practice with solutions` | At least five problems: routine, routine, standard, stretch or transfer, find-the-error. Each has a full solution in `<details markdown="1"><summary>Solution</summary>` |
| `## Common mistakes` | At least three bullets: the mistake, how to notice it |
| `## Why it matters` | 40 to 220 words. Application examples stay short and are tagged by field (Train, Inf, Rob, Ctrl, Sim, HW, DB) |
| `## Self-test` | At least five numbered questions, answers inside `<details markdown="1"><summary>Answers</summary>` |
| `## Teacher's notes` | Inside `<details markdown="1">`: what to emphasise, a board plan, questions to ask, how to spot a misconception, what to cut when short of time |
| `## Go further` | Two or three optional extensions |

### Study notes

- **Teach it, do not summarise it.** A student with only this page and a pencil must be able to do the Task and the Check. Every technique the Task uses is explained here first.
- Intuition first, then the statement, then the derivation or proof, then a numerical example. Prove what can be proved at this level; where something is only stated, say so.
- At least two worked examples with every step shown, and the checks that catch slips (for example a perpendicularity check or a length check).
- Do not reuse the numbers of the Task or the Check line. Do not give away the Task.
- At least one figure on most days (at least four per week). A figure must show something the words cannot do as well.
- A short `python` block (numpy or sympy, at most 15 lines) on days where it helps. Each block runs on its own and is executed by the checker.
- About 1,200 to 2,000 words including formulas.

### Day 6 (checkpoint)

`**Purpose.**`, `**Rules.**`, `**You need.**`, then: `## The week on one page` (every definition, formula and idea of the week, in a form a student could copy onto a card), `## Today's work` (plan block), `## Marking scheme and worked solutions` (marks and a full worked solution for each part of the checkpoint), `## Repair paths` (a table: part, day to redo, what to review), `## Bridge problem` (one problem that needs earlier weeks, with a full hidden solution), `## Cumulative review` (at least four questions from earlier weeks, with hidden solutions), `## Reflection` (three prompts) and `## Teacher's notes`.

## Teaching guide

`# Week N teaching guide`, then these `##` sections in order: The week at a glance; Learning outcomes; Before the week: prerequisite check (five numbered questions with hidden answers, and what to do if students fail); Day-by-day teaching plan (a `### Day N` for each of the six days, each with a minute-by-minute plan for the three hours, the board work, and the questions to ask); Misconceptions and how to meet them (a table); Pacing for slow and fast classes; Questions for discussion and oral checks; Assessment (how to run and mark Day 6, thresholds, what to do after a failed part); Materials; Resources to preview (which resources carry the label Metadata checked or Unverified candidate and must be previewed).

## Rules for all new text

1. **Mathematics only in `$...$` or `$$...$$`.** No `\(` `\[`, no Unicode symbols for mathematics. In table cells write absolute values and norms as `\lvert x\rvert` and `\Vert x\Vert`, never with `|`.
2. **Every number is recomputed** in `scripts/verify/wNN.py` with sympy or numpy, using the helper `Checker` in `scripts/verify/_check.py`. A number that is not in the verification script does not go into a lesson.
3. **No web addresses in new text.** Cite resources by their ID (for example `W03V2`). Do not state video runtimes or timestamps that the resource tables do not already give. Do not claim that a video was watched.
4. **Respect the conventions** in [Conventions](conventions.md): column vectors, natural logarithms, the stated Fourier and DFT conventions.
5. **Applications are examples.** One or two sentences each. No engineering lessons, and no new mathematical subjects beyond the week's scope. Laplace and Z transforms are not taught.
6. **British English.** Plain, direct sentences, addressed to the student as "you". No emoji. No em dashes. No filler such as "in this lesson we will explore". No hype.
7. **Figures** come from code. Import `scripts/figures/style.py`; never set colours by hand. Give every image a descriptive alt text and a caption in italics ("*Figure 3.1. ...*").
8. **Hidden solutions** use `<details markdown="1">` followed by a blank line, so they render both on GitHub and on the site.

## Checks

```bash
make lessons    # structure, wording rules, locked plan blocks, runs every python block
make verify     # recomputes every number in scripts/verify/
make figures    # redraws every figure
make site       # builds the website (fails on a broken internal link)
```

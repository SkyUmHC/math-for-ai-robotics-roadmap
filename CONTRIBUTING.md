# Contributing

Thank you for helping to improve this course. The most useful contributions are corrections: a wrong answer in a lesson or on a Check line, a resource that moved or no longer matches its Day, a lecture whose content does not fit the label it carries, or an explanation a student could not follow.

## Reporting a problem

Open an issue and choose the form that fits:

- **Mathematical error**: a wrong or unclear Task, Check line, explanation or example.
- **Resource problem**: a broken link, a lecture that does not match its Day, a wrong verification label, or access that differs from what the table says.

Give the week and Day (for example "Week 7, Day 4"), the resource ID if there is one (for example `W07V8`), and what you found. For a mathematical error, include your own working.

## Making a change

1. Edit the Markdown files in `docs/`. A week lives in `docs/weeks/week-NN-<name>/`: `index.md` is the week's plan, `day-1-...md` to `day-6-...md` are the lesson pages, `teaching-guide.md` is for the teacher. Do not edit anything in `downloads/`; those files are generated.
2. The roadmap text of a day sits between `<!-- plan:start -->` and `<!-- plan:end -->` and is locked by a hash. To correct it, change it on purpose, run `make plan-lock`, and say in the pull request what you changed and why.
3. If you changed a number in a lesson, change the matching check in `scripts/verify/wNN.py`. If you changed a figure, change `scripts/figures/wNN.py` and run `make figures`; do not edit the SVG files by hand.
4. Run `make check lessons verify` (and `make site` if you changed links between pages). All must pass.
5. If you changed a web address, run `make links` and say in the pull request what it reported.
6. Open a pull request using the template.

To write the lessons of a week that is still marked "Plan", follow the [authoring guide](docs/guide/authoring-guide.md), then set `"lessons": true` for that week in `scripts/manifest.json` and run `python3 scripts/site/week_tables.py`.

## Rules for the content

- **Mathematics only in `$...$` or `$$...$$`.** Do not use `\(`, `\[` or Unicode mathematical symbols.
- **Inside table cells, write absolute values and norms as `\lvert x\rvert` and `\Vert x\Vert`**, never with a bare `|` or `\|`, because a pipe splits the cell.
- **Check every answer.** A new or changed Task needs a recomputed Check line, and every number in a written lesson needs a check in `scripts/verify/wNN.py`.
- **No em dashes, no emoji, no web addresses inside lessons** (cite resources by their ID, for example `W02V6`). `make lessons` checks this.
- **Keep the examples short.** An example answers "why does this matter" in a sentence or two. It is not an engineering lesson.
- **One label per resource, and be honest about it.**
  - *Content checked*: you read the transcript, PDF or page text.
  - *Metadata checked*: you opened the page and confirmed the title, author and assignment.
  - *Unverified candidate*: you saw it only in a list or search result.
  - *Unavailable*: access failed.

  Do not write "Content checked" for a video you did not read or watch the content of. Do not invent runtimes, timestamps or addresses; if the page does not show a runtime, say that.
- **Keep resource IDs stable.** IDs look like `W05V3` (week 5, video 3); R is a reading, E an example source, A an alternative non-YouTube video. If you add a row, use the next unused number for that week and letter.
- **Use the repository conventions** in [docs/guide/conventions.md](docs/guide/conventions.md): column vectors, natural logarithms, and the stated Fourier and DFT conventions.

## Style

Plain, direct sentences. No filler, no slogans. A Task states exactly what to compute. A Check line gives the answer and the step a student is most likely to get wrong.

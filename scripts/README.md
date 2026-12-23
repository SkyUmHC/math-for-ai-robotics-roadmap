# Scripts

| Script | What it does |
|---|---|
| `manifest.json` | The order of the guide pages, weeks and days, how far headings shift in the single-file roadmap, and which weeks have complete written lessons (`"lessons": true`). |
| `check_structure.py` | Checks the roadmap: each week's `index.md` plus the plan block of each day page. Required sections, six days with Watch/Task/Check/Keep, resource IDs that days cite exist in the tables, table shape, LaTeX delimiters, and that the guide and weeks assemble. `make check`. |
| `check_lessons.py` | Checks the lesson pages and teaching guides of every week marked complete: section order, outcomes, at least five practice problems with solutions, self-test, teacher's notes, word counts, figures and their alt text, no em dashes, emoji or web addresses, and runs every `python` block. For every week it checks that the plan blocks match the hashes in `plan_blocks.json`. `make lessons` (`--week N`, `--no-run`). |
| `plan_lock.py`, `plan_blocks.json` | The hash of every day's plan block. Re-lock only after a deliberate correction: `make plan-lock`. |
| `verify/` | `wNN.py` recomputes every number, worked example and answer in Week NN's lessons (SymPy for exact arithmetic, NumPy and SciPy for numerics), using the small `Checker` in `_check.py`. `run_all.py` runs them all. `make verify`. |
| `figures/` | `wNN.py` draws Week NN's figures as SVG into `docs/assets/figures/wNN/`, with the shared palette and fonts in `style.py`. The output is deterministic, so a redraw changes no file unless the figure changed. `make figures`. |
| `site/` | `hooks.py` (MkDocs hooks: live counts and week cards on the home page, the week and day line on lesson pages, the "in preparation" note on plan-only days), `gen_nav.py` (writes the navigation into `mkdocs.yml`; `make nav`), `week_tables.py` (the lesson table on the page of each complete week), `make_images.py` (the home-page illustrations and logo; `make images`). |
| `check_links.py` | Requests every `http(s)` address in `README.md` and `docs/` once, with a generic browser identifier, and prints the HTTP status. Some sites refuse scripts (mathworks.com and datacamp.com course pages returned 403); those are reported as warnings. A YouTube page that answers 200 only shows the page loaded, not that the video matches its title. `make links`. |
| `assemble.py` | Joins the guide pages, each week's `index.md` and each day's plan block into the single Markdown file the exports use. Lesson notes and anything between `<!-- site:start -->` and `<!-- site:end -->` are left out. |
| `export/` | Builds the PDF and Word roadmap. `make pdf docx`. Output goes to `build/`. |

## Requirements

- Python 3.10 or later, with `pip install -r requirements-docs.txt` (MkDocs, Material, NumPy, SciPy, SymPy, Matplotlib, PyYAML).
- For the exports: `pandoc` 3.1 or later; for the PDF also `pdflatex` with the `titlesec`, `colortbl`, `longtable`, `booktabs`, `needspace`, `mathpazo` and `helvet` packages (TeX Live "recommended" and "extra" collections cover these). `export/stub/lmodern.sty` is a small stand-in that selects Palatino and Helvetica; it is put first on the TeX search path on purpose, so the build does not depend on whether `lmodern` is installed.
- The Word file has been checked only as a valid archive that contains the expected text. It has not been opened in Microsoft Word, so look at it there before sending it to anyone.

## Rebuilding the committed downloads

```bash
make pdf docx
cp build/Mathematics_for_AI_and_Robotics_Roadmap_v2.pdf  downloads/Mathematics-for-AI-and-Robotics-Roadmap-v2.7.pdf
cp build/Mathematics_for_AI_and_Robotics_Roadmap_v2.docx downloads/Mathematics-for-AI-and-Robotics-Roadmap-v2.7.docx
```

The version label on the cover and in the footer is set in `export/build_pdf.py`, `export/build_docx.py`, `export/post_docx.py` and `export/pdf_header.tex`. Change all four when you release a new version.

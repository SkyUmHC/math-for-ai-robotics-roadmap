# Scripts

| Script | What it does |
|---|---|
| `check_structure.py` | Checks the 18 weekly files: required sections, six Days with Watch/Task/Check/Keep, resource IDs that Days cite exist in the tables, table shape, LaTeX delimiters, and that `docs/` and `weeks/` assemble. Exit status 1 on any problem. |
| `check_links.py` | Requests every `http(s)` address in the Markdown once, with a generic browser identifier, and prints the HTTP status. Some sites refuse scripts (mathworks.com and datacamp.com course pages returned 403); those are reported as warnings. A YouTube page that answers 200 only shows the page loaded, not that the video matches its title. |
| `assemble.py` | Joins `docs/` and `weeks/` into the single Markdown file the exports use, using `manifest.json` for the order and heading levels. |
| `manifest.json` | Order of the files and how far their headings are shifted from the single-file layout. Edit it only if you add, remove or reorder files. |
| `export/` | Builds the PDF and Word files. `export/build.sh pdf` or `docx`, or `make pdf docx` from the repository root. Output goes to `build/`. |

## Requirements for the exports

- Python 3.9 or later (standard library only).
- `pandoc` 3.1 or later.
- For the PDF: `pdflatex` with the `titlesec`, `colortbl`, `longtable`, `booktabs`, `needspace`, `mathpazo` and `helvet` packages (TeX Live "recommended" and "extra" collections cover these). `export/stub/lmodern.sty` is a small stand-in that selects Palatino and Helvetica; it is put first on the TeX search path on purpose, so the build does not depend on whether `lmodern` is installed.
- For the Word file: nothing beyond pandoc and Python. The footer and styles are edited directly in the `.docx` archive by `export/make_ref.py` and `export/post_docx.py`.

The Word file has been checked only as a valid archive that contains the expected text. It has not been opened in Microsoft Word, so look at it there before sending it to anyone.

## Rebuilding the committed downloads

```bash
make pdf docx
cp build/Mathematics_for_AI_and_Robotics_Roadmap_v2.pdf  downloads/Mathematics-for-AI-and-Robotics-Roadmap-v2.1.pdf
cp build/Mathematics_for_AI_and_Robotics_Roadmap_v2.docx downloads/Mathematics-for-AI-and-Robotics-Roadmap-v2.1.docx
```

The version label on the cover and in the footer is set in `export/build_pdf.py`, `export/build_docx.py`, `export/post_docx.py` and `export/pdf_header.tex`. Change all four when you release a new version.

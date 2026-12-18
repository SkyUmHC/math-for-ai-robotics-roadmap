# Changelog

All notable changes to the roadmap are listed here, newest first.

## 2.3: 18 December 2026

- Written lessons for Week 3 (Linear Algebra II): projection, least squares, Gram-Schmidt and QR, eigenvalues including complex eigenvalues and powers, the SVD with low-rank approximation and conditioning, and a closed-notes checkpoint, with a teaching guide and seven figures drawn by code. `scripts/verify/w03.py` recomputes every number (592 checks).

## 2.2: 18 December 2026

- Written lessons for Weeks 1 and 2: twelve day pages with study notes, worked examples, figures, practice with folded solutions, common mistakes, a self-test and teacher's notes, two closed-notes checkpoints with marking schemes and repair paths, and a teaching guide for each week. The other sixteen weeks keep their complete daily plans; their lessons are in preparation.
- Every number in the written lessons is recomputed by `scripts/verify/w01.py` and `w02.py`; every figure is drawn by `scripts/figures/w01.py` and `w02.py`; every code block in a lesson is run by `scripts/check_lessons.py`.
- A website built from `docs/` with MkDocs and the Material theme: home page with the key strengths and illustrations, week cards, rendered mathematics, light and dark themes, and a progress tracker kept in the reader's browser. Published by `.github/workflows/pages.yml`.
- New layout: one folder per week in `docs/weeks/`, guides in `docs/guide/`. Each day's roadmap text is locked by a hash inside its lesson page, and `scripts/assemble.py` rebuilds the single-file roadmap from those blocks, so the PDF and Word roadmap are unchanged in content.
- Licence holder set to SkyUmHC.

## 2.1: 14 December 2026

- Added an "Alternative video sources (not YouTube)" table to every week: 180 rows in all, 139 of them on Coursera, the rest on DataCamp, NPTEL, Stanford Engineering Everywhere, the Internet Archive, DeepLearning.AI, MathWorks, edX and the University of Utah. Each row says which Days it can replace.
- Second Coursera pass: 94 lecture-level rows quoting lecture titles and lengths as displayed on the course pages.
- Checked all 91 YouTube addresses against their titles. Three Week 13 video IDs pointed at the wrong lectures and were corrected.
- Fixed a Week 4 table row in which a bare `|` inside a formula split the cell; formulas inside tables now use `\lvert`, `\rvert` and `\Vert`.
- Added the guide sections: key idea, key strengths, how this roadmap differs from a normal one, why learn this mathematics, and how a teacher teaches with it. Every week gained a "Why this week matters" note.
- Moved the source into a repository: one file per week and per guide section, validation scripts, and reproducible PDF and Word builds.

## 2.0: 13 December 2026

- Rebuilt the earlier 17-week draft as an 18-week roadmap of 18 hours a week (324 hours): linear algebra over two weeks, a new first week of foundations (adding complex numbers and number bases), numerical error with calculus, matrix calculus, differential and difference equations before the probability block, two weeks of discrete mathematics, geometry, and two weeks of Fourier. Laplace and Z transforms were removed.
- Added the course map with the examples, the earlier weeks each week builds on, and a bridge problem for each week from Week 3.
- Wrote the weekly plans: overall purpose, scope and fit, resource tables with verification labels, solved practice, known gaps, and six daily sessions with a checked answer for every Task.

## 1.0: earlier draft

- The 17-week learning-material roadmap that 2.0 was refined from.

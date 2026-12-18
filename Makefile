PYTHON ?= python3

.PHONY: all check lessons verify figures site serve links assemble pdf docx plan-lock nav images clean

all: check lessons verify pdf docx

check:            ## roadmap structure, resource IDs, LaTeX delimiters, assembly
	$(PYTHON) scripts/check_structure.py

lessons:          ## lesson pages: template, sections, word counts, runnable code, figures
	$(PYTHON) scripts/check_lessons.py

verify:           ## recompute every number quoted in the lessons
	$(PYTHON) scripts/verify/run_all.py

figures:          ## redraw every figure from code
	$(PYTHON) scripts/figures/run_all.py

images:           ## redraw the site illustrations
	$(PYTHON) scripts/site/make_images.py

nav:              ## regenerate the site navigation in mkdocs.yml
	$(PYTHON) scripts/site/gen_nav.py

site: nav         ## build the website into build/site
	mkdocs build --strict -d build/site

serve: nav        ## preview the website at http://127.0.0.1:8000
	mkdocs serve

links:
	$(PYTHON) scripts/check_links.py

assemble:         ## the single-file roadmap used by the PDF and Word build
	$(PYTHON) scripts/assemble.py build/roadmap.md

plan-lock:        ## re-lock the plan blocks after a deliberate change to the roadmap text
	$(PYTHON) scripts/plan_lock.py

pdf docx: scripts/export/build.sh
	bash scripts/export/build.sh $@

clean:
	rm -rf build

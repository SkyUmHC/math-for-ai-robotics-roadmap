PYTHON ?= python3

.PHONY: check links pdf docx all clean assemble

all: check pdf docx

check:
	$(PYTHON) scripts/check_structure.py

links:
	$(PYTHON) scripts/check_links.py

assemble:
	$(PYTHON) scripts/assemble.py build/roadmap.md

pdf docx: scripts/export/build.sh
	bash scripts/export/build.sh $@

clean:
	rm -rf build

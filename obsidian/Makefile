FILES := \
	app.json \
	appearance.json \
	graph.json \
	hotkeys.json \
	snippets/custom.css \
	snippets/types.json \
	templates.json

DIST_DIR ?=
override DIST_DIR := $(patsubst ~/%,$(HOME)/%,$(DIST_DIR))

.PHONY: help
help:
	@echo ""
	@echo "  TARGETS"
	@echo "    distclean ... Remove all files from DIST_DIR."
	@echo "    install   ... Install files to DIST_DIR."
	@echo ""
	@echo "  EXAMPLES"
	@echo "    make install DIST_DIR=/path/to/.obsidian"
	@echo "    make distclean DIST_DIR=/path/to/.obsidian"
	@echo ""

.PHONY: install
install: $(FILES)
	@if [ -z "$(DIST_DIR)" ]; then \
		echo "Error: DIST_DIR is not set"; \
		exit 1; \
	fi
	@mkdir -p "$(DIST_DIR)/snippets"
	@set -e; for file in $(FILES); do \
		cp "$$file" "$(DIST_DIR)/$$file"; \
	done

.PHONY: distclean
distclean:
	@set -e; for file in $(FILES); do \
		rm -f "$(DIST_DIR)/$$file"; \
	done
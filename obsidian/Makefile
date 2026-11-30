FILES := \
	app.json \
	appearance.json \
	daily-notes.json \
	graph.json \
	hotkeys.json \
	snippets/custom.css \
	snippets/types.json \
	templates.json

TEMPLATE_FILES := $(wildcard templates/*.md)

DIST_DIR ?=
override DIST_DIR := $(patsubst ~/%,$(HOME)/%,$(DIST_DIR))
VAULT_DIR = $(DIST_DIR)/..

.PHONY: help
help:
	@echo ""
	@echo "  TARGETS"
	@echo "    distclean ... Remove managed config files and templates."
	@echo "    install   ... Install config to DIST_DIR and templates to its parent vault."
	@echo ""
	@echo "  EXAMPLES"
	@echo "    make install DIST_DIR=/path/to/.obsidian"
	@echo "    make distclean DIST_DIR=/path/to/.obsidian"
	@echo ""

.PHONY: check-dist-dir
check-dist-dir:
	@if [ -z "$(DIST_DIR)" ]; then \
		echo "Error: DIST_DIR is not set"; \
		exit 1; \
	fi

.PHONY: install
install: check-dist-dir $(FILES) $(TEMPLATE_FILES)
	@mkdir -p "$(DIST_DIR)/snippets" "$(VAULT_DIR)/templates"
	@set -e; for file in $(FILES); do \
		cp "$$file" "$(DIST_DIR)/$$file"; \
	done
	@set -e; for file in $(TEMPLATE_FILES); do \
		cp "$$file" "$(VAULT_DIR)/$$file"; \
	done

.PHONY: distclean
distclean: check-dist-dir
	@set -e; for file in $(FILES); do \
		rm -f "$(DIST_DIR)/$$file"; \
	done
	@set -e; for file in $(TEMPLATE_FILES); do \
		rm -f "$(VAULT_DIR)/$$file"; \
	done

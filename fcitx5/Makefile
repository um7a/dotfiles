FILES := \
	config \
	profile \
	conf/notifications.conf

DIST_DIR ?= $(HOME)/.config/fcitx5

.PHONY: help
help:
	@echo ""
	@echo "  TARGETS"
	@echo "    check     ... Check for differences between installed files and repository files."
	@echo "    distclean ... Remove all files installed by the install target."
	@echo "    install   ... Install files."
	@echo ""

.PHONY: check
check:
	@for file in $(FILES); do \
		diff -u "$$file" "$(DIST_DIR)/$$file"; \
		status=$$?; \
		case $$status in \
			0) echo "$$file: no differences found." ;; \
			1) ;; \
			*) exit $$status ;; \
		esac; \
	done

.PHONY: distclean
distclean:
	@set -e; for file in $(FILES); do \
		rm "$(DIST_DIR)/$$file"; \
	done

.PHONY: install
install: $(FILES)
	@set -e; for file in $(FILES); do \
		install -D -m 644 "$$file" "$(DIST_DIR)/$$file"; \
	done

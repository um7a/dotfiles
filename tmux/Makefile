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
	@diff -u tmux.conf ~/.tmux.conf; \
	status=$$?; \
	case $$status in \
		0) echo "No differences found." ;; \
		1) exit 0 ;; \
		*) exit $$status ;; \
	esac

.PHONY: distclean
distclean:
	@rm ~/.tmux.conf

.PHONY: install
install: tmux.conf
	cp tmux.conf ~/.tmux.conf

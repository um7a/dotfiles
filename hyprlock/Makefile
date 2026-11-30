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
	@diff -u hyprlock.conf ~/.config/hypr/hyprlock.conf; \
	status=$$?; \
	case $$status in \
		0) echo "No differences found." ;; \
		1) exit 0 ;; \
		*) exit $$status ;; \
	esac

.PHONY: distclean
distclean:
	@rm ~/.config/hypr/hyprlock.conf

.PHONY: install
install: hyprlock.conf
	@cp hyprlock.conf ~/.config/hypr/hyprlock.conf

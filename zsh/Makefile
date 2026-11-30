.PHONY: help
help:
	@echo ""
	@echo "  TARGETS"
	@echo "    build     ... Build files."
	@echo "    check     ... Check for differences between installed files and repository files."
	@echo "    clean     ... Clean files."
	@echo "    distclean ... Remove all files installed by the install target."
	@echo "    install   ... Install files."
	@echo ""

.PHONY: check
check:
	@differences=0; \
	for file in zsh-syntax-highlighting zsh-autosuggestions git-prompt.sh zshrc; do \
		case $$file in \
			git-prompt.sh) installed="$(HOME)/.zsh/git/$$file" ;; \
			zshrc) installed="$(HOME)/.zshrc" ;; \
			*) installed="$(HOME)/.zsh/$$file" ;; \
		esac; \
		diff -ru "$$file" "$$installed"; \
		status=$$?; \
		case $$status in \
			0) ;; \
			1) differences=1 ;; \
			*) exit $$status ;; \
		esac; \
	done; \
	if [ "$$differences" -eq 0 ]; then \
		echo "No differences found."; \
	fi

.PHONY: distclean
distclean:
	@rm -rf ~/.zsh/zsh-syntax-highlighting ~/.zsh/zsh-autosuggestions
	@rm ~/.zsh/git/git-prompt.sh ~/.zshrc

zsh-syntax-highlighting:
	git clone --branch 0.8.0 https://github.com/zsh-users/zsh-syntax-highlighting.git

zsh-autosuggestions:
	git clone --branch v0.7.1 https://github.com/zsh-users/zsh-autosuggestions.git

git-prompt.sh:
	curl -O https://raw.githubusercontent.com/git/git/refs/tags/v2.50.1/contrib/completion/git-prompt.sh

.PHONY: build
build: zsh-syntax-highlighting zsh-autosuggestions git-prompt.sh

.PHONY: install
install: zsh-syntax-highlighting zsh-autosuggestions git-prompt.sh zshrc
	mkdir -p ~/.zsh
	cp -r zsh-syntax-highlighting ~/.zsh
	cp -r zsh-autosuggestions ~/.zsh
	mkdir -p ~/.zsh/git
	cp git-prompt.sh ~/.zsh/git
	cp zshrc ~/.zshrc

.PHONY: clean
clean:
	rm -rf zsh-syntax-highlighting
	rm -rf zsh-autosuggestions
	rm git-prompt.sh

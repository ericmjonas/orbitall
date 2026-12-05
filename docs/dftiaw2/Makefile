# The book is written in a Google Doc. `make sync` turns it into chapters/*.tex
# and `make` builds the PDF. Run make in the project's env, for example:
#
#     micromamba run -n orbitall make sync
#
# GDOC is the book's doc and tab. An optional local.mk (not in Git) can set the
# service account's key, or point at another doc; see README.md:
#
#     CREDS := <path to the service account's key>.json
-include local.mk

GDOC   ?= https://docs.google.com/document/d/1TdH68VpeEIerG5072wyWrv3r9aqVy0DVy4l1rt_rczY/edit?tab=t.0
CREDS  ?= $(GOOGLE_APPLICATION_CREDENTIALS)
PYTHON ?= python
GDOCTEX := $(PYTHON) -m orbitall.tools.gdoctex

.DEFAULT_GOAL := pdf
.PHONY: pdf sync resync guide chapter chapters watch clean distclean help

pdf: ## Build the whole book: build/main.pdf
	latexmk

sync: ## Pull the Google Doc into chapters/*.tex and gdoc-book.tex
	@test -n "$(GDOC)" || { echo "sync: set GDOC in local.mk (see README.md)"; exit 1; }
	$(GDOCTEX) sync "$(GDOC)" --creds "$(CREDS)"

resync: ## Convert the doc as last fetched (build/gdoc.json) again, offline
	$(GDOCTEX) sync --json build/gdoc.json $(if $(GDOC),"$(GDOC)")

# Adding the tab needs Editor access to the doc. With Commenter access, add an
# empty top-level tab named "formatting rules" yourself first. The first run
# suggests the text and, once that is accepted, the second its formatting.
guide: ## Suggest a tab in the Google Doc that explains how to write in it (run twice; TITLE=<tab's name>)
	@test -n "$(GDOC)" || { echo "guide: set GDOC in local.mk (see README.md)"; exit 1; }
	$(GDOCTEX) guide "$(GDOC)" --creds "$(CREDS)" $(if $(TITLE),--title "$(TITLE)")

# A chapter by itself builds much faster than the book: `make chapter-preface`,
# or `make chapter NAME=preface`. References to other chapters show as ??.
chapter-%: chapters/%.tex ## Build one chapter by itself: build/chapter-<name>.pdf
	latexmk -jobname=chapter-$* -usepretex='\def\onlychapter{$*}' chapter.tex

chapter: ## The same, as `make chapter NAME=<name>`
	@test -n "$(NAME)" || { echo "chapter: give NAME=<name>, one of: $(CHAPTERS)"; exit 1; }
	@$(MAKE) --no-print-directory chapter-$(NAME)

CHAPTERS := $(patsubst chapters/%.tex,%,$(wildcard chapters/*.tex))
chapters: $(addprefix chapter-,$(CHAPTERS)) ## Build every chapter by itself

watch: ## Rebuild when files change, with a live preview (NAME=<name> for one chapter)
	latexmk -pvc $(if $(NAME),-jobname=chapter-$(NAME) -usepretex='\def\onlychapter{$(NAME)}' chapter.tex)

clean: ## Remove most build files but keep the PDFs
	latexmk -c

distclean: ## Remove everything that was built
	rm -rf build

help: ## List targets
	@awk -F ':.*## ' '/^[a-z%-]+:.*## / {printf "  %-12s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

.DEFAULT_GOAL := help
.NOTPARALLEL:
.PHONY: help setup test check feeds select transcripts asr papers render link index stats dashboard readme public all

help: ## List the targets
	@awk -F ':.*## ' '/^[a-z]+:.*## / { printf "  %-12s %s\n", $$1, $$2 }' $(MAKEFILE_LIST)

setup: ## Install dependencies, including the local ASR engines
	uv sync --extra asr

test: ## Run the test suite
	uv run pytest

check: ## Run ruff, pytest, the extraction gate and kb lint
	uv run ruff check .
	uv run pytest
	uv run kb mined validate --all
	uv run kb lint run

feeds: ## Sync podcast feeds into the catalog
	uv run kb feeds sync

select: ## Rank episodes and write the selection
	uv run kb select run

transcripts: ## Fetch publisher and caption transcripts
	uv run kb transcripts fetch

asr: ## Transcribe uncovered episodes, keeping the Mac awake
	caffeinate -i uv run kb asr run

papers: ## Resolve, fetch and extract papers and reports
	uv run kb papers resolve
	uv run kb papers fetch
	uv run kb papers extract

render: ## Render vault notes from mined extractions, then seed notes for new names
	uv run kb render run
	uv run kb stubs run --from-mined

link: ## Autolink taxonomy terms across the vault
	uv run kb link run

index: ## Rebuild the search index
	uv run kb search index

stats: ## Refresh Home stats and the Index catalog
	uv run kb stats run

dashboard: ## Build the teaching dashboard into dashboard/dist/index.html
	uv run kb dashboard build

readme: ## Redraw the status board and refresh the numbers in README.md
	uv run kb readme build

public: ## Publish committed main to the public copy, without transcripts or paper text
	scripts/publish-public.sh

all: feeds select transcripts asr papers render link index stats dashboard readme ## Run the whole pipeline in order

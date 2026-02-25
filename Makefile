.PHONY: install test lint format sync-data clean

# ── Install ──────────────────────────────────────────────────────────
install:               ## Create venv & install project with dev deps
	uv venv
	uv pip install -e ".[dev]"
	uv pip install pre-commit
	pre-commit install

# ── Quality ──────────────────────────────────────────────────────────
test:                  ## Run pytest
	pytest

lint:                  ## Lint with ruff & type-check with mypy
	ruff check src/ tests/
	mypy src/

format:                ## Auto-format code with black & isort
	black src/ tests/ scripts/
	isort src/ tests/ scripts/

# ── Data ─────────────────────────────────────────────────────────────
sync-data:             ## Scrape latest draws into data/toto.db
	python -m toto_research.data.scraper

# ── Misc ─────────────────────────────────────────────────────────────
clean:                 ## Remove caches and build artefacts
	find . -type d -name __pycache__ -exec rm -rf {} +
	rm -rf .pytest_cache .mypy_cache .ruff_cache dist build *.egg-info

help:                  ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

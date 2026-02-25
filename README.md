# 🎱 Toto Research

> A data-driven toolkit for analysing TOTO lottery draws — scrape historical results, run statistical tests, train prediction models, generate number-picking strategies, and simulate outcomes.

---

## 📂 Project Structure

```
toto-research/
├── pyproject.toml              # Project metadata & dependencies (PEP 621 / uv / pip)
├── Makefile                    # Dev-workflow shortcuts
├── .pre-commit-config.yaml     # Pre-commit hooks (black, isort, ruff)
├── .gitignore
│
├── src/toto_research/          # Installable source package
│   ├── __init__.py
│   ├── data/                   # Data ingestion — scraping & SQLite storage
│   ├── stats/                  # Statistical tests (chi-square, runs, entropy …)
│   ├── models/                 # ML prediction models (sklearn pipelines)
│   ├── strategy/               # Number-picking strategies & ticket generators
│   └── sim/                    # Monte-Carlo simulation engine
│
├── scripts/                    # Runnable CLI scripts
├── notebooks/                  # Jupyter notebooks for EDA & reporting
├── tests/                      # Pytest test suite
├── data/                       # SQLite databases (gitignored)
├── reports/                    # Generated plots, HTML reports, PDFs
└── docs/                       # Project documentation
```

## 🚀 Quick Start

### Prerequisites

| Tool | Version |
|------|---------|
| Python | ≥ 3.11 |
| [uv](https://docs.astral.sh/uv/) | latest (recommended) |

### Installation

```bash
# Clone the repo
git clone <repo-url> && cd toto-research

# One-command setup (creates venv, installs deps, activates pre-commit)
make install

# — or manually with uv —
uv venv
uv pip install -e ".[dev]"
pre-commit install
```

## 🧪 Development

| Command | Purpose |
|---------|---------|
| `make test` | Run the full pytest suite |
| `make lint` | Lint with **ruff** + type-check with **mypy** |
| `make format` | Auto-format with **black** & **isort** |
| `make sync-data` | Scrape the latest draws into `data/toto.db` |
| `make clean` | Remove caches and build artefacts |

## 📦 Modules Overview

### `toto_research.data`
Scrapes historical TOTO results from the official website and stores them in a local **SQLite** database. Provides a clean `pandas.DataFrame` API for downstream modules.

### `toto_research.stats`
Runs statistical tests on draw history:
- **Frequency analysis** — hot / cold / overdue numbers
- **Chi-square test** — uniform distribution check
- **Runs test** — serial independence
- **Entropy** — randomness metric

### `toto_research.models`
Trains scikit-learn pipelines to detect (or disprove) patterns in draw sequences. Supports feature engineering from lagged draws, gap analysis, and positional stats.

### `toto_research.strategy`
Implements number-picking heuristics:
- Statistical coverage (balanced hot/cold)
- Wheeling systems
- Random baseline

### `toto_research.sim`
Monte-Carlo simulation engine that replays strategies against historical or synthetic draws to estimate expected returns, hit-rates, and bankroll trajectories.

## 🧰 Tech Stack

| Category | Libraries |
|----------|-----------|
| Data & Numerics | `pandas`, `numpy`, `scipy`, `statsmodels` |
| Visualization | `matplotlib`, `seaborn`, `plotly` |
| Machine Learning | `scikit-learn` |
| Web Scraping | `beautifulsoup4`, `requests`, `lxml` |
| Notebooks | `jupyter`, `ipykernel` |
| Dev Tools | `pytest`, `black`, `isort`, `mypy`, `ruff`, `pre-commit` |

## ⚠️ Disclaimer

This project is for **educational and research purposes only**. Lottery draws are inherently random; no model or strategy can guarantee winnings. Play responsibly.

## 📄 License

MIT

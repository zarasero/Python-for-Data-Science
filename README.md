# Python for Data Science

A structured exercise repository for learning **Python fundamentals** and **data science workflows**, aligned with the 42 *Piscine Data Science* curriculum. The project progresses from core language skills through NumPy, Pandas, object-oriented design, and statistics, then through SQL, visualization, and unsupervised learning on e‑commerce customer data.

**Also available:** [README in Russian (подробно)](README.ru.md)

---

## Table of contents

1. [Overview](#overview)
2. [Repository layout](#repository-layout)
3. [Prerequisites](#prerequisites)
4. [Python track (modules 0–4)](#python-track-modules-04)
5. [Data Science track (modules d0–d4)](#data-science-track-modules-d0d4)
6. [Running exercises](#running-exercises)
7. [PostgreSQL and Docker (module d0)](#postgresql-and-docker-module-d0)
8. [External data files](#external-data-files)
9. [Packaging (`ft_package`, module 0 ex09)](#packaging-ft_package-module-0-ex09)
10. [Libraries and dependencies](#libraries-and-dependencies)
11. [Notes for evaluators and learners](#notes-for-evaluators-and-learners)

---

## Overview

| Track | Folders | Focus |
|-------|---------|--------|
| **Python** | `0/` … `4/` | Language, NumPy, Pandas, OOP, stats & decorators |
| **Data Science** | `d0/` … `d4/` | PostgreSQL, SQL ETL, Matplotlib, sklearn clustering |

Each module contains numbered exercises (`ex00`, `ex01`, …). Most Python scripts expose a `main()` guard and are meant to be executed directly or imported by peer exercises (for example `load_csv.py` in module 2).

---

## Repository layout

```
Python-for-Data-Science/
├── 0/          # Python basics & packaging
├── 1/          # NumPy & image processing
├── 2/          # Pandas & Gapminder CSVs
├── 3/          # OOP (inheritance, MRO, calculator)
├── 4/          # Descriptive statistics & higher-order functions
├── d0/         # Docker / PostgreSQL bootstrap
├── d1/         # SQL schemas & data fusion
├── d2/         # Intro visualization (pie, charts, boxplots)
├── d3/         # Distributions & elbow (k selection)
└── d4/         # RFM features, clustering, advanced plots
```

---

## Prerequisites

- **Python 3.10+** (type hints and modern syntax are used throughout).
- **pip** for installing packages (see [Libraries and dependencies](#libraries-and-dependencies); root `requirements.txt` for a one-line install).
- For **d0–d4**: **Docker** and **Docker Compose** for PostgreSQL; optional local Postgres if you mirror the same database name and credentials as in the scripts.
- For **module 2**: CSV datasets from the Gapminder / subject materials (not bundled in this repo).

---

## Python track (modules 0–4)

### Module `0` — Python foundations

| Exercise | Topic | What you practice |
|----------|--------|-------------------|
| `ex00` | Hello | Lists, tuples, sets, dicts; mutability |
| `ex01` | format_ft_time | `time`, `datetime`, formatting |
| `ex02` | find_ft_type | `type()`, objects, return conventions |
| `ex03` | NULL_not_found | `None`, booleans, `np.nan`, exceptions |
| `ex04` | whatis | Parity, `try` / `except`, program arguments |
| `ex05` | building | `string` module: `ascii_letters`, `digits`, `punctuation` |
| `ex06` | sos | Morse code from text input |
| `ex07` | filterstring | Higher-order functions on word lists |
| `ex08` | ft_filter | Reimplementing `filter()` without builtins |
| `ex09` | ft_package | Build & publish a small setuptools package (`count_in_list`) |

### Module `1` — NumPy and images

| Exercise | Topic | What you practice |
|----------|--------|-------------------|
| `ex00` | give_bmi | Vectorized BMI, limits on arrays |
| `ex01` | array2D | 2D list slicing with validation |
| `ex02`–`ex03` | load_image, zoom | `ft_load`, Pillow, array shape & slicing |
| `ex04` | rotate | Manual transpose vs NumPy |
| `ex05` | pimp_image | Channel operations: invert, RGB tweaks, greyscale |

### Module `2` — Pandas and exploratory plots

| Exercise | Topic | What you practice |
|----------|--------|-------------------|
| `ex00`–`ex03` | load_csv | Safe CSV loading, column selection |
| `ex01` | aff_life | Life expectancy trends by country |
| `ex02` | aff_pop | Population display with suffix parsing (`k`, `M`, `B`) |
| `ex03` | projection_life | Merge life expectancy & GNP, scatter for year 1900 |

Shared helper: `load(path) -> pd.DataFrame | None` with basic error handling.

### Module `3` — Object-oriented Python

| Exercise | Topic | What you practice |
|----------|--------|-------------------|
| `ex00` | S1E9 | Abstract `Character`, concrete `Stark` |
| `ex01` | S1E7 | Multiple inheritance: `Baratheon`, `Lannister` |
| `ex02` | DiamondTrap | Diamond problem / MRO with `King` |
| `ex03`–`ex04` | ft_calculator | Stateful calculator class |
| `ex02` | S1E7 / S1E9 | `__str__`, `__repr__`, family attributes |

### Module `4` — Statistics and functional patterns

| Exercise | Topic | What you practice |
|----------|--------|-------------------|
| `ex00` | statistics | `ft_statistics`: mean, median, quartiles, var, std |
| `ex01` | in_out | Passing functions as arguments (`square`, `pow`, `outer`) |
| `ex02` | callLimit | Call-count decorator / limit pattern |
| `ex03` | new_student | `Student` class with generated IDs |

---

## Data Science track (modules d0–d4)

### Module `d0` — Infrastructure

| Exercise | Content |
|----------|---------|
| `ex00` | `Dockerfile` + `docker-compose.yml` for PostgreSQL 17 |
| `ex02`–`ex04` | SQL table definitions, items schema |
| `ex03` | `automatic_table.sh` — automation around table creation |

Database service name: `piscineds-db`, port **5432**, persistent volume `postgres_data`.

### Module `d1` — SQL and consolidation

| Exercise | Content |
|----------|---------|
| `ex01` | `customers_table.sql` — unified `customers` from partitioned `data_202_*` tables |
| `ex02` | `remove_duplicates.sql` |
| `ex03` | `fusion.sql` — joining / merging operational data |

### Module `d2` — First visual analytics

| Exercise | Content |
|----------|---------|
| `ex00` | Pie charts |
| `ex01` | Time / event charts |
| `ex02` | Boxplots (`mustache.py` pattern) |
| `ex03` | `Building.py` — histograms from aggregated SQL |
| `ex04` | `elbow.py` — inertia vs *k* for KMeans |
| `ex05` | `Clustering.py` — early clustering pipeline |

### Module `d3` — Refinement

Same exercise themes as `d2` with stricter subject requirements: styling, bins, elbow interpretation, and clustering output.

### Module `d4` — RFM and customer segmentation

| Exercise | Content |
|----------|---------|
| `ex00`–`ex01` | Distribution and event visualizations |
| `ex02` | Boxplots with outlier control |
| `ex03` | `Building.py` — frequency / monetary histograms |
| `ex04` | `elbow.py` — choose cluster count |
| `ex05` | `Clustering.py` — **RFM** (recency, frequency, monetary) via SQL, `StandardScaler`, **KMeans**, labeled scatter plots |

RFM queries aggregate purchases from the `customers` table created in **d1**.

---

## Running exercises

From the repository root (adjust paths as needed):

```bash
# Single script
python 0/ex04/whatis.py 14
python 2/ex03/projection_life.py

# Module with local imports — run from the exercise directory
cd 2/ex03
python projection_life.py
```

SQL scripts are applied with `psql` against database `piscineds` after Docker is up:

```bash
psql -h localhost -U <user> -d piscineds -f d1/ex01/customers_table.sql
```

Python scripts in **d2–d4** that use `psycopg2` expect:

- Host: `localhost`
- Database: `piscineds`
- Credentials as defined in each file (align with your `.env` in **d0**).

Visualization scripts usually call `plt.show()`; use a GUI backend or save figures if running headless.

---

## PostgreSQL and Docker (module d0)

1. Copy or create `.env` next to `d0/ex00/docker-compose.yml` (user, password, database — match your Python connection strings).
2. Start the stack:

```bash
cd d0/ex00
docker compose up -d --build
```

3. Load raw / staging tables per subject instructions, then run **d1** SQL to build `customers`.
4. Run **d2** → **d4** Python exercises in order so clustering builds on fused data.

---

## External data files

Module **2** expects Gapminder-style CSVs in the working directory or paths stated in the subject, for example:

- `life_expectancy_years.csv`
- `income_per_person_gdppercapita_ppp_inflation_adjusted.csv`
- `population_total.csv` (and related files for `aff_pop`)

These are **not** committed to this repository; download them from the course materials and place them where `load()` is invoked.

---

## Packaging (`ft_package`, module 0 ex09)

Directory: `0/ex09/`

```bash
cd 0/ex09
pip install -e .
python -c "from ft_package import count_in_list; print(count_in_list([1,2,1], 1))"
```

`pyproject.toml` declares the package metadata and MIT license. See `0/ex09/README.md` for the minimal package readme.

---

## Libraries and dependencies

### Quick install

```bash
pip install -r requirements.txt
```

Core only (matches most graded exercises):

```bash
pip install numpy pandas matplotlib scikit-learn psycopg2-binary pillow setuptools wheel
```

### Third-party Python packages

| Package | PyPI name | Role in this repo | Modules |
|---------|-----------|-------------------|---------|
| **NumPy** | `numpy` | Arrays, BMI, image buffers, vector ops | `1/*`, plots with image data |
| **Pandas** | `pandas` | `read_csv`, merges, `read_sql_query`, RFM frames | `2/*`, `d2`–`d4` |
| **Matplotlib** | `matplotlib` | Line/scatter plots, pie, histograms, boxplots, styles | `1` (display), `2`, `d2`–`d4` |
| **Pillow** | `pillow` | `PIL.Image` load/save, RGB arrays | `1/ex02`–`ex05` |
| **scikit-learn** | `scikit-learn` | `KMeans`, `StandardScaler`, inertia (elbow) | `d2`–`d4` |
| **Psycopg2** | `psycopg2` or `psycopg2-binary` | PostgreSQL connections and SQL → DataFrame | `d2`–`d4` |
| **Setuptools** | `setuptools` | Build backend for `ft_package` | `0/ex09` |
| **Wheel** | `wheel` | Wheel builds (packaging) | `0/ex09` |

**scikit-learn** symbols used explicitly:

- `sklearn.cluster.KMeans` — customer segmentation (`Clustering.py`, `elbow.py`)
- `sklearn.preprocessing.StandardScaler` — scale recency / frequency / monetary before clustering

**Matplotlib** extras in the data track:

- `plt.style.use("seaborn-v0_8-whitegrid")` — bundled matplotlib style (no separate `seaborn` import required on recent matplotlib)
- `pandas` SQL integration via `pd.read_sql_query(..., conn)`

### Standard library (no pip install)

Used across modules for subjects that forbid extra packages in early exercises:

| Module | Examples in repo |
|--------|------------------|
| `abc` | Abstract `Character` (`3/ex00`, `S1E9.py`) |
| `dataclasses` | `Student` (`4/ex03/new_student.py`) |
| `datetime`, `time` | Unix epoch output (`0/ex01`) |
| `math` | `math.isnan` (`0/ex03`) |
| `os` | Image paths (`1/ex02`–`ex04`) |
| `random`, `string` | Random student IDs (`4/ex03`) |
| `sys` | CLI arguments (`0/ex04`, `ex06`, `ex07`, `ex05`) |
| `typing` | `Any`, `Callable`, annotations (`4/ex00`, `ex01`) |

### Infrastructure (not Python packages)

| Tool | Version / image | Purpose |
|------|-----------------|--------|
| **Docker** | — | Run PostgreSQL locally |
| **Docker Compose** | v2+ | `d0/ex00/docker-compose.yml` |
| **PostgreSQL** | `17.6-bookworm` (Dockerfile) | Database `piscineds`, table `customers` |
| **psql** | client CLI | Apply `d1/*.sql` scripts |

### Optional tooling (in `requirements.txt`, not required for grading)

| Package | Use case |
|---------|----------|
| `ipython` | Interactive debugging |
| `jupyter` | Notebooks for EDA |
| `pytest` | Local tests |
| `black`, `ruff` | Formatting and linting |

### Suggested minimum versions

Listed in `requirements.txt` (e.g. `numpy>=1.24`, `pandas>=2.0`, `matplotlib>=3.7`, `scikit-learn>=1.3`). Use a **virtual environment** so campus Python 3.10+ stays clean:

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux / macOS
source .venv/bin/activate
pip install -r requirements.txt
```

---

## Notes for evaluators and learners

- **Style**: Exercises follow 42 naming (`ft_*`), explicit `main()` blocks, and subject-driven I/O formats.
- **Imports**: Several folders rely on sibling modules (`load_csv.py`, `S1E9.py`); run from the exercise directory or set `PYTHONPATH` accordingly.
- **Secrets**: Database passwords in sample scripts are for local dev; use `.env` and Docker secrets in real deployments—do not commit production credentials.
- **Progression**: Complete **0→4** before **d0→d4** unless you already know Python; the data track assumes comfort with Pandas and basic SQL.

---

## Author & license

Package **ft_package** (`0/ex09`) lists author **zserobia** and **MIT** license. Other exercises are personal/course submissions; refer to your campus regulations for redistribution.

---

*Last updated: curriculum-aligned summary of all modules in this repository.*
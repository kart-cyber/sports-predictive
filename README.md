# sportspredict

Point-in-time-correct sports outcome prediction and betting-edge backtesting pipeline.
Starts with **MLB** (pybaseball + MLB Stats API) and **NBA** (nba_api), and is designed to
extend to other sports.

## Goals

- Predict game outcomes / win probability.
- Backtest predictions against **historical closing moneylines** to measure *real edge*,
  not just classification accuracy.
- Be strictly **leakage-free**: every feature is point-in-time correct (e.g. a player's team
  reflects who they played for on the game date, not their current team).
- Use **time-based** train/val/test splits and walk-forward evaluation only.

## Layered architecture

Data flows one direction; each layer has a single responsibility:

```
ingestion  ->  pit (point-in-time)  ->  features  ->  dataset  ->  models  ->  backtest
   |               |                      |             |            |            |
 cache +      as-of-date roster/     rolling/rest/  versioned    swappable   Brier/logloss/
 rate limit   team resolver          home-away      parquet+     LR/XGB +    calibration +
 per source   (sport-agnostic)       (pre-game      DuckDB       time-CV     market edge
                                      shifted)                                (walk-forward)
```

Key invariant: **`features` never re-fetches from the network** — it reads normalized raw
data from `data/raw/`, so features can be recomputed without re-hitting APIs.

## Pipeline stages

```bash
make ingest      # pull raw game logs / schedules / odds into data/raw
make features    # build features + assemble versioned modeling dataset
make train       # train + calibrate a model, save to artifacts/
make backtest    # evaluate model vs. closing lines, write a report
make test        # run unit + leakage + integration tests
```

## Setup

1. `cp .env.example .env` and fill in API keys.
2. `pip install -e ".[dev]"`
3. Edit `config/*.yaml` (date ranges, split cutoffs, rate limits).
4. Run the pipeline stages above.

## Layout

See the folder tree and per-file responsibilities in the project docs. High level:

- `config/` — YAML settings per sport + global + model registry.
- `src/sportspredict/` — the package (ingestion, pit, features, dataset, models, backtest, pipeline).
- `data/` — cache/raw/interim/processed (all gitignored).
- `artifacts/` — trained models + backtest reports (gitignored).
- `notebooks/` — exploration only, never imported by the package.
- `scripts/` — operational one-offs (backfill, integrity checks).
- `tests/` — unit, leakage, and integration tests.

> Status: scaffold only. Modules currently contain docstring stubs describing their
> responsibility — no implementation yet.

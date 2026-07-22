.PHONY: install ingest features train backtest test lint format clean

install:
	pip install -e ".[dev]"

# --- pipeline stages (thin wrappers over src/sportspredict/pipeline) ---
ingest:
	python -m sportspredict.pipeline.ingest

features:
	python -m sportspredict.pipeline.build_features

train:
	python -m sportspredict.pipeline.train_model

backtest:
	python -m sportspredict.pipeline.run_backtest

# --- quality ---
test:
	pytest

lint:
	ruff check src tests
	mypy

format:
	ruff format src tests

clean:
	rm -rf data/cache/* data/interim/* artifacts/*

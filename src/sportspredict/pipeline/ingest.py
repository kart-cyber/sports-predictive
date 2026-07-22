"""Ingest stage (entrypoint: `python -m sportspredict.pipeline.ingest`).

Responsibility:
    Orchestrate raw pulls per sport/date range (game logs, schedules, odds) into
    data/raw, using the ingestion sources (cache + rate limit handled there).
"""

"""Bulk historical ingest for a sport / season range.

Responsibility:
    Operational one-off to backfill many seasons of raw data at once (respecting
    cache + rate limits). Not part of the routine pipeline.

Usage (planned):
    python scripts/backfill_history.py --sport nba --start 2015-16 --end 2024-25
"""

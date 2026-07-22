"""Spot-check point-in-time integrity.

Responsibility:
    Operational check that the roster resolver returns correct team assignments
    around known real-world trades (a human-auditable sanity check separate from
    the automated leakage tests).

Usage (planned):
    python scripts/verify_pit_integrity.py --sport nba
"""

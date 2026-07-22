"""Canonical, versioned dataset schema.

Responsibility:
    Define the modeling-table columns + dtypes and a schema version:
    game_id, date, home_team, away_team, <features...>, actual_outcome,
    closing_moneyline. Version bumps when features change so old datasets remain
    interpretable.
"""

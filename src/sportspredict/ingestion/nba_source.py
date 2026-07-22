"""NBA data source (nba_api).

Responsibility:
    Wrap nba_api endpoints (game logs, box scores, schedules) and normalize
    their output into the shared internal schema. Isolates nba_api quirks/breakage
    to this one file.
"""

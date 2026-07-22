"""Rolling / windowed stats.

Responsibility:
    Compute last-N-game rolling stats. All windows are shifted so the current
    game is excluded — centralizing the shift so this classic leakage source is
    handled once, correctly.
"""

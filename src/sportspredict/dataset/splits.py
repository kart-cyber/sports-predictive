"""Time-based splits.

Responsibility:
    Produce train/val/test splits and walk-forward folds using the declarative
    cutoff dates from config. Random/shuffled splits are intentionally not
    supported here.
"""

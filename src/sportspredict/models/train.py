"""Training orchestration.

Responsibility:
    Fit the selected model with time-based cross-validation (expanding/rolling
    window, optional embargo), apply calibration, and return a trained artifact.
    Never uses shuffled k-fold.
"""

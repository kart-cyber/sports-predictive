"""Walk-forward backtest engine.

Responsibility:
    Run the walk-forward backtest loop (train-up-to-date, predict-next), apply
    the strategy, and produce P&L and closing-line-value (CLV) style reporting.
    Walk-forward mirrors deployment and avoids lookahead in evaluation itself.
"""

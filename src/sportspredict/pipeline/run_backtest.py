"""Backtest stage (entrypoint: `python -m sportspredict.pipeline.run_backtest`).

Responsibility:
    Load a trained model + dataset, run the walk-forward backtest against closing
    lines, and write a report (metrics + P&L/CLV) to artifacts/.
"""

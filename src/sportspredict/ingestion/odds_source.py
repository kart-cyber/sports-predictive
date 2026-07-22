"""Historical odds ingestion (closing moneylines).

Responsibility:
    Fetch/normalize historical *closing* moneylines (the lines we backtest
    against). Kept separate because odds usually come from a different provider
    and format than game data.

Note:
    Free historical closing-line data is the hardest input to source; the
    provider choice is an open decision (paid API vs. scraped archives).
"""

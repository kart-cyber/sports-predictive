"""On-disk response cache.

Responsibility:
    Cache raw API responses keyed by request params so we don't re-hit APIs.
    Owns the TTL policy: finalized/historical data can cache indefinitely, while
    recent/in-progress games use a short TTL (see config.cache).
"""

"""Abstract data source contract.

Responsibility:
    Define ``AbstractDataSource`` — the common interface every source (NBA, MLB,
    odds) implements: how to build a cache key from request params, how fetching
    is wrapped by the cache + rate limiter, and normalization into the shared
    internal schema. This is what makes sources swappable and consistent.
"""

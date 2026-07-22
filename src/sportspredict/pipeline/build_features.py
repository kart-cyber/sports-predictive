"""Feature-build stage (entrypoint: `python -m sportspredict.pipeline.build_features`).

Responsibility:
    Transform data/raw -> features -> versioned modeling dataset. Reads only from
    disk (never the network), so features can be recomputed without re-fetching.
"""

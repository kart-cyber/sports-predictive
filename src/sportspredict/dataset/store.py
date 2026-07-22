"""Dataset storage.

Responsibility:
    Read/write versioned parquet partitions (partitioned by sport/season),
    queried via DuckDB. Owns dataset versioning on disk.
"""

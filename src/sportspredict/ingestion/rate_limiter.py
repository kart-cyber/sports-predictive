"""Reusable rate limiter.

Responsibility:
    Token-bucket / minimum-interval throttle shared by all sources so every API
    is rate-limited by construction (nba_api in particular is rate-sensitive).
"""

"""Canonical path resolver.

Responsibility:
    Single source of truth for the on-disk data layout (cache/raw/interim/
    processed/artifacts). No other module should hardcode paths; they call
    helpers here so the layout can change in one place.
"""

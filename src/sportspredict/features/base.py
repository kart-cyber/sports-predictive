"""Feature builder contract.

Responsibility:
    Define the ``FeatureBuilder`` interface. Every builder REQUIRES an as-of-date
    and may only receive source rows at or before it — the contract itself is a
    leakage guardrail.
"""

"""Point-in-time roster / team-assignment resolver (sport-agnostic).

Responsibility:
    Reconstruct "which team did this player/participant belong to AS OF date D"
    by deriving it from actual game-log appearances rather than current-roster
    endpoints. This is the keystone that prevents mid-season-trade leakage.

    Generalizes across sports: the rule (last appearance strictly before D wins)
    is sport-independent.
"""

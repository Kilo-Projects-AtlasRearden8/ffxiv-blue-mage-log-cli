"""Spell-set planning with FFXIV equipped-set limits."""

from .data import MAX_EQUIPPED


class SetPlanError(ValueError):
    pass


def plan_set(learned_spells, size=24):
    """Pick spells for an equipped set.

    Returns a list of spells fitting the equipped-set limit. Raises
    SetPlanError if the request is invalid or too few spells are learned.
    """
    if not isinstance(size, int) or isinstance(size, bool):
        raise SetPlanError("set size must be a whole number")
    if size < 1:
        raise SetPlanError("set size must be at least 1")
    if size > MAX_EQUIPPED:
        raise SetPlanError(f"set size cannot exceed {MAX_EQUIPPED} equipped spells")
    if len(learned_spells) < size:
        raise SetPlanError(
            f"only {len(learned_spells)} spells learned, need {size} for the set"
        )
    return list(learned_spells)[:size]


def validate_equipped_set(spell_ids):
    """Return True if a proposed equipped set is within the limit."""
    return len(spell_ids) <= MAX_EQUIPPED

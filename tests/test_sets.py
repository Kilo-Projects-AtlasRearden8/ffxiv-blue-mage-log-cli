"""Tests for spell-set planning."""

from bluelog.data import SPELLS
from bluelog.sets import MAX_EQUIPPED, SetPlanError, plan_set, validate_equipped_set


def test_plan_set_with_enough_spells():
    learned = SPELLS[:30]
    chosen = plan_set(learned, 24)
    assert len(chosen) == 24


def test_plan_set_default_size():
    learned = SPELLS[:30]
    chosen = plan_set(learned)
    assert len(chosen) == 24


def test_plan_set_cannot_exceed_equipped_limit():
    learned = SPELLS[:30]
    try:
        plan_set(learned, MAX_EQUIPPED + 1)
    except SetPlanError:
        pass
    else:
        raise AssertionError("expected SetPlanError for oversized set")


def test_plan_set_needs_enough_learned():
    learned = SPELLS[:5]
    try:
        plan_set(learned, 24)
    except SetPlanError:
        pass
    else:
        raise AssertionError("expected SetPlanError when too few spells learned")


def test_plan_set_invalid_size():
    learned = SPELLS[:30]
    for bad in (0, -1, "24", 2.5):
        try:
            plan_set(learned, bad)
        except SetPlanError:
            continue
        else:
            raise AssertionError(f"expected SetPlanError for size {bad!r}")


def test_validate_equipped_set():
    assert validate_equipped_set(list(range(24))) is True
    assert validate_equipped_set(list(range(25))) is False

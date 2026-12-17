"""Tests for spell tracking logic."""

from bluelog.tracker import Tracker


def make_tracker(learned=None):
    return Tracker(learned_ids=learned or [])


def test_progress_empty():
    tracker = make_tracker()
    info = tracker.progress()
    assert info["learned"] == 0
    assert info["total"] > 0
    assert info["percent"] == 0.0
    assert info["remaining"] == info["total"]


def test_progress_after_learning():
    tracker = make_tracker(["white_wind", "aqua_breath"])
    info = tracker.progress()
    assert info["learned"] == 2
    assert info["percent"] > 0


def test_learn_and_unlearn():
    tracker = make_tracker()
    spell = tracker.learn("White Wind")
    assert spell is not None
    assert tracker.is_learned("white_wind")
    spell = tracker.unlearn("White Wind")
    assert tracker.is_learned("white_wind") is False


def test_learn_unknown_returns_none():
    tracker = make_tracker()
    assert tracker.learn("not a spell") is None


def test_unlearn_unknown_returns_none():
    tracker = make_tracker()
    assert tracker.unlearn("not a spell") is None


def test_learned_and_unlearned_lists_partition():
    tracker = make_tracker(["white_wind"])
    learned_ids = {s["id"] for s in tracker.learned_spells()}
    unlearned_ids = {s["id"] for s in tracker.unlearned_spells()}
    assert "white_wind" in learned_ids
    assert "white_wind" not in unlearned_ids
    assert learned_ids | unlearned_ids == {s["id"] for s in tracker.spells}
    assert learned_ids & unlearned_ids == set()


def test_can_learn_more_boundary():
    tracker = make_tracker()
    assert tracker.can_learn_more() is True

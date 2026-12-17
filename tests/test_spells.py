"""Tests for the embedded FFXIV blue magic spell catalog."""

from bluelog.data import MAX_LEARNED, MAX_EQUIPPED, find_spell, spell_ids, spell_names, validate_spell_data, SPELLS


def test_catalog_validates():
    validate_spell_data()


def test_catalog_nonempty():
    assert len(SPELLS) > 0


def test_spell_entries_have_required_fields():
    for spell in SPELLS:
        assert set(spell.keys()) == {"id", "name", "kind", "source"}
        assert spell["id"]
        assert spell["name"]
        assert spell["kind"] in {"damage", "healing", "utility", "defense"}
        assert spell["source"]


def test_spell_ids_are_unique():
    ids = spell_ids()
    assert len(ids) == len(set(ids))


def test_spell_names_are_unique():
    names = spell_names()
    assert len(names) == len(set(names))


def test_find_spell_by_id():
    assert find_spell("white_wind")["name"] == "White Wind"


def test_find_spell_by_name_case_insensitive():
    assert find_spell("WHITE WIND")["id"] == "white_wind"
    assert find_spell("White Wind")["id"] == "white_wind"


def test_find_spell_unknown_returns_none():
    assert find_spell("not a spell") is None
    assert find_spell("") is None

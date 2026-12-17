"""Tracking logic for learned spells and completion progress."""

from .data import SPELLS, MAX_LEARNED, find_spell, spell_ids


class Tracker:
    def __init__(self, spells=SPELLS, learned_ids=None):
        self.spells = list(spells)
        self.learned_ids = set(learned_ids or [])

    def by_id(self, spell_id):
        for spell in self.spells:
            if spell["id"] == spell_id:
                return spell
        return None

    def learn(self, query):
        """Mark a spell learned. Returns the spell dict, or None if unknown."""
        spell = find_spell(query)
        if spell is None:
            return None
        self.learned_ids.add(spell["id"])
        return spell

    def unlearn(self, query):
        """Mark a spell not learned. Returns the spell dict, or None if unknown."""
        spell = find_spell(query)
        if spell is None:
            return None
        self.learned_ids.discard(spell["id"])
        return spell

    def is_learned(self, spell_id):
        return spell_id in self.learned_ids

    def learned_spells(self):
        return [spell for spell in self.spells if spell["id"] in self.learned_ids]

    def unlearned_spells(self):
        return [spell for spell in self.spells if spell["id"] not in self.learned_ids]

    def progress(self):
        total = len(self.spells)
        learned = len(self.learned_ids)
        pct = round((learned / total) * 100, 1) if total else 0.0
        return {
            "learned": learned,
            "total": total,
            "percent": pct,
            "remaining": total - learned,
        }

    def can_learn_more(self):
        return len(self.learned_ids) < MAX_LEARNED

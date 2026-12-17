"""Local-first persistence for the blue mage spell log.

State is stored as a JSON file on the user's machine. No accounts, no keys,
no network access.
"""

import json
import os

DEFAULT_STATE_FILE = ".bluelog_state.json"


class Store:
    def __init__(self, path=DEFAULT_STATE_FILE):
        self.path = path

    def load(self):
        """Return the set of learned spell ids. Missing file means empty log."""
        if not os.path.exists(self.path):
            return set()
        with open(self.path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
        if not isinstance(data, dict):
            return set()
        learned = data.get("learned", [])
        if not isinstance(learned, list):
            return set()
        return set(str(item) for item in learned)

    def save(self, learned_ids):
        """Persist the set of learned spell ids."""
        data = {"learned": sorted(learned_ids)}
        with open(self.path, "w", encoding="utf-8") as handle:
            json.dump(data, handle, indent=2)
            handle.write("\n")


def default_store():
    return Store(DEFAULT_STATE_FILE)

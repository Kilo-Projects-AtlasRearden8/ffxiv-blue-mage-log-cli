"""Embedded catalog of FFXIV Blue Magic spells.

Each spell entry has:
- id: stable machine identifier
- name: in-game spell name
- kind: damage / healing / utility / defense
- source: where the spell is learned (open world, dungeon, trial, raid, hunt)

This is a starter catalog of common blue magic spells, not game assets and not
an exhaustive list of every spell in the game.
"""

SPELLS = [
    {"id": "aqua_breath", "name": "Aqua Breath", "kind": "damage", "source": "open world"},
    {"id": "aurora", "name": "Aurora", "kind": "healing", "source": "open world"},
    {"id": "bad_breath", "name": "Bad Breath", "kind": "utility", "source": "open world"},
    {"id": "bilbo_blast", "name": "Bilbo Blast", "kind": "damage", "source": "open world"},
    {"id": "billy_goat_blow", "name": "Billy Goat Blow", "kind": "damage", "source": "open world"},
    {"id": "branching_bolt", "name": "Branching Bolt", "kind": "damage", "source": "dungeon"},
    {"id": "bright", "name": "Bright", "kind": "damage", "source": "trial"},
    {"id": "cold_fog", "name": "Cold Fog", "kind": "utility", "source": "dungeon"},
    {"id": "cursed_sphere", "name": "Cursed Sphere", "kind": "utility", "source": "open world"},
    {"id": "diamondback", "name": "Diamondback", "kind": "defense", "source": "open world"},
    {"id": "dimensional_shift", "name": "Dimensional Shift", "kind": "utility", "source": "trial"},
    {"id": "flying_sardine", "name": "Flying Sardine", "kind": "damage", "source": "open world"},
    {"id": "frightful_roar", "name": "Frightful Roar", "kind": "utility", "source": "open world"},
    {"id": "gast", "name": "Gast", "kind": "utility", "source": "open world"},
    {"id": "jaculare", "name": "Jaculare", "kind": "damage", "source": "open world"},
    {"id": "jettatura", "name": "Jettatura", "kind": "utility", "source": "open world"},
    {"id": "magic_hammer", "name": "Magic Hammer", "kind": "utility", "source": "dungeon"},
    {"id": "matra_magic", "name": "Matra Magic", "kind": "damage", "source": "open world"},
    {"id": "mercury_punch", "name": "Mercury Punch", "kind": "damage", "source": "open world"},
    {"id": "memento_mori", "name": "Memento Mori", "kind": "damage", "source": "trial"},
    {"id": "moon_flute", "name": "Moon Flute", "kind": "damage", "source": "open world"},
    {"id": "nether_blast", "name": "Nether Blast", "kind": "damage", "source": "raid"},
    {"id": "nightbloom", "name": "Nightbloom", "kind": "damage", "source": "open world"},
    {"id": "pale_rider", "name": "Pale Rider", "kind": "damage", "source": "open world"},
    {"id": "planetary_wormhole", "name": "Planetary Wormhole", "kind": "utility", "source": "raid"},
    {"id": "power_attack", "name": "Power Attack", "kind": "damage", "source": "open world"},
    {"id": "pitch_perfect", "name": "Pitch Perfect", "kind": "damage", "source": "dungeon"},
    {"id": "ripple", "name": "Ripple", "kind": "damage", "source": "dungeon"},
    {"id": "ripper_rip", "name": "Ripper Rip", "kind": "damage", "source": "open world"},
    {"id": "self_destruct", "name": "Self-Destruct", "kind": "damage", "source": "open world"},
    {"id": "song_of_torment", "name": "Song of Torment", "kind": "utility", "source": "open world"},
    {"id": "spectral_floe", "name": "Spectral Floe", "kind": "damage", "source": "trial"},
    {"id": "splash", "name": "Splash", "kind": "damage", "source": "open world"},
    {"id": "sticky_tongue", "name": "Sticky Tongue", "kind": "utility", "source": "open world"},
    {"id": "stotram", "name": "Stotram", "kind": "healing", "source": "open world"},
    {"id": "tail_screw", "name": "Tail Screw", "kind": "damage", "source": "dungeon"},
    {"id": "thorns", "name": "Thorns", "kind": "defense", "source": "open world"},
    {"id": "thorns_of_rose", "name": "Thorns of Rose", "kind": "defense", "source": "open world"},
    {"id": "thousand_needles", "name": "Thousand Needles", "kind": "damage", "source": "open world"},
    {"id": "transfusion", "name": "Transfusion", "kind": "healing", "source": "open world"},
    {"id": "updraft", "name": "Updraft", "kind": "utility", "source": "open world"},
    {"id": "vampire", "name": "Vampire", "kind": "healing", "source": "open world"},
    {"id": "water_cannon", "name": "Water Cannon", "kind": "damage", "source": "open world"},
    {"id": "white_wind", "name": "White Wind", "kind": "healing", "source": "open world"},
    {"id": "wind_slap", "name": "Wind Slap", "kind": "damage", "source": "open world"},
    {"id": "whistle", "name": "Whistle", "kind": "utility", "source": "open world"},
    {"id": "wing_buffet", "name": "Wing Buffet", "kind": "damage", "source": "open world"},
]


def spell_ids():
    return [spell["id"] for spell in SPELLS]


def spell_names():
    return [spell["name"] for spell in SPELLS]


def find_spell(query):
    """Find a spell by id or name (case-insensitive). Returns the spell dict or None."""
    q = query.strip().lower()
    for spell in SPELLS:
        if spell["id"].lower() == q or spell["name"].lower() == q:
            return spell
    return None


def validate_spell_data():
    """Raise ValueError if the embedded catalog is malformed."""
    seen_ids = set()
    seen_names = set()
    for spell in SPELLS:
        for key in ("id", "name", "kind", "source"):
            if key not in spell or not spell[key]:
                raise ValueError(f"spell missing {key}: {spell}")
        if spell["id"] in seen_ids:
            raise ValueError(f"duplicate spell id: {spell['id']}")
        if spell["name"] in seen_names:
            raise ValueError(f"duplicate spell name: {spell['name']}")
        seen_ids.add(spell["id"])
        seen_names.add(spell["name"])


MAX_EQUIPPED = 24
MAX_LEARNED = 48

"""Command-line interface for bluelog."""

import argparse
import sys

from . import __version__
from .data import MAX_EQUIPPED, MAX_LEARNED, find_spell, spell_names, validate_spell_data
from .sets import SetPlanError, plan_set, validate_equipped_set
from .store import Store
from .tracker import Tracker


def build_parser():
    parser = argparse.ArgumentParser(
        prog="bluelog",
        description="Offline FFXIV Blue Mage spell log and set planner.",
    )
    parser.add_argument("--version", action="version", version=f"bluelog {__version__}")

    sub = parser.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list", help="List catalog spells and learned status")
    p_list.add_argument("--unlearned", action="store_true", help="Show only unlearned spells")
    p_list.add_argument("--state", default=".bluelog_state.json")

    p_learn = sub.add_parser("learn", help="Mark a spell as learned")
    p_learn.add_argument("spell", help="Spell name or id")
    p_learn.add_argument("--state", default=".bluelog_state.json")

    p_unlearn = sub.add_parser("unlearn", help="Mark a spell as not learned")
    p_unlearn.add_argument("spell", help="Spell name or id")
    p_unlearn.add_argument("--state", default=".bluelog_state.json")

    p_progress = sub.add_parser("progress", help="Show completion progress")
    p_progress.add_argument("--state", default=".bluelog_state.json")

    p_plan = sub.add_parser("plan", help="Plan an equipped spell set")
    p_plan.add_argument("size", type=int, nargs="?", default=24, help=f"Spells in the set (1-{MAX_EQUIPPED})")
    p_plan.add_argument("--state", default=".bluelog_state.json")

    p_state = sub.add_parser("state", help="Print the state file path")
    p_state.add_argument("--state", default=".bluelog_state.json")

    return parser


def format_spell(spell, learned):
    marker = "[x]" if learned else "[ ]"
    return f"{marker} {spell['name']} ({spell['kind']}, {spell['source']})"


def cmd_list(args, tracker):
    spells = tracker.unlearned_spells() if args.unlearned else tracker.spells
    for spell in spells:
        print(format_spell(spell, tracker.is_learned(spell["id"])))
    return 0


def cmd_learn(args, tracker, store):
    spell = tracker.learn(args.spell)
    if spell is None:
        print(f"Unknown spell: {args.spell}")
        print("Known spells: " + ", ".join(spell_names()))
        return 1
    tracker.learned_ids.add(spell["id"])
    store.save(tracker.learned_ids)
    print(f"Learned: {spell['name']}")
    return 0


def cmd_unlearn(args, tracker, store):
    spell = tracker.unlearn(args.spell)
    if spell is None:
        print(f"Unknown spell: {args.spell}")
        return 1
    store.save(tracker.learned_ids)
    print(f"Marked unlearned: {spell['name']}")
    return 0


def cmd_progress(args, tracker):
    info = tracker.progress()
    print(
        f"Blue magic progress: {info['learned']}/{info['total']} spells "
        f"({info['percent']}%), {info['remaining']} remaining"
    )
    if tracker.can_learn_more():
        print(f"Learned cap: up to {MAX_LEARNED} spells total.")
    else:
        print("Learned cap reached.")
    return 0


def cmd_plan(args, tracker):
    try:
        chosen = plan_set(tracker.learned_spells(), args.size)
    except SetPlanError as exc:
        print(f"Cannot plan set: {exc}")
        return 1
    print(f"Equipped set ({len(chosen)} spells):")
    for spell in chosen:
        print(f"  - {spell['name']} ({spell['kind']})")
    print(f"Within equipped limit: {validate_equipped_set([s['id'] for s in chosen])}")
    return 0


def cmd_state(args):
    print(args.state)
    return 0


COMMANDS = {
    "list": cmd_list,
    "learn": cmd_learn,
    "unlearn": cmd_unlearn,
    "progress": cmd_progress,
    "plan": cmd_plan,
    "state": cmd_state,
}


def main(argv=None):
    validate_spell_data()
    parser = build_parser()
    args = parser.parse_args(argv)
    store = Store(args.state)
    tracker = Tracker(learned_ids=store.load())
    command = COMMANDS[args.command]
    if args.command in ("learn", "unlearn"):
        return command(args, tracker, store)
    if args.command in ("list", "progress", "plan"):
        return command(args, tracker)
    return command(args)


if __name__ == "__main__":
    sys.exit(main())

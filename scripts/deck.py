#!/usr/bin/env python3
"""deck.py — Lightweight CLI for managing presentation deck state.

Usage:
    python3 deck.py init --title "Q3 Strategy" --audience leadership --mode full-deck
    python3 deck.py status
    python3 deck.py lock frame
    python3 deck.py unlock frame
    python3 deck.py next
"""

import argparse
import sys
from datetime import date
from pathlib import Path

try:
    import yaml
except ImportError:
    import json as yaml
    yaml.safe_load = yaml.loads
    yaml.dump = lambda d, f, **kw: f.write(yaml.dumps(d, indent=2))

DECK_FILE = Path("deck.yaml")
STAGES = ["frame", "story", "data", "design", "render"]
MODES = ["full-deck", "exec-brief", "pitch-deck", "fundraising"]
THEMES = ["generic", "bold", "corporate", "delft"]


def load():
    if not DECK_FILE.exists():
        print("No deck.yaml found. Run: deck.py init")
        sys.exit(1)
    with open(DECK_FILE) as f:
        return yaml.safe_load(f)


def save(deck):
    with open(DECK_FILE, "w") as f:
        yaml.dump(deck, f, default_flow_style=False, sort_keys=False)


def cmd_init(args):
    if DECK_FILE.exists() and not args.force:
        print("deck.yaml already exists. Use --force to overwrite.")
        sys.exit(1)
    deck = {
        "title": args.title,
        "mode": args.mode,
        "theme": args.theme,
        "audience": args.audience,
        "created": str(date.today()),
        "last_stage": None,
        "stages": {s: {"done": False} for s in STAGES},
        "locks": [],
    }
    save(deck)
    print(f"Initialized: {args.title} ({args.mode}, {args.theme}) for {args.audience}")


def cmd_status(args):
    deck = load()
    print(f"Deck: {deck['title']}")
    print(f"Mode: {deck['mode']}  |  Theme: {deck.get('theme', 'generic')}  |  Audience: {deck['audience']}")
    print(f"Created: {deck['created']}  |  Last stage: {deck.get('last_stage', '-')}")
    print()
    for s in STAGES:
        info = deck["stages"].get(s, {})
        done = info.get("done", False)
        locked = s in deck.get("locks", [])
        marker = "[x]" if done else "[ ]"
        lock_tag = " LOCKED" if locked else ""
        updated = f"  (updated {info['updated']})" if info.get("updated") else ""
        print(f"  {marker} {s}{lock_tag}{updated}")
    nxt = next((s for s in STAGES if not deck["stages"].get(s, {}).get("done")), None)
    if nxt:
        print(f"\nNext: {nxt}")
    else:
        print("\nAll stages complete.")


def cmd_lock(args):
    deck = load()
    stage = args.stage
    if stage not in STAGES:
        print(f"Unknown stage: {stage}. Choose from: {', '.join(STAGES)}")
        sys.exit(1)
    if stage not in deck.get("locks", []):
        deck.setdefault("locks", []).append(stage)
        save(deck)
    print(f"Locked: {stage}")


def cmd_unlock(args):
    deck = load()
    stage = args.stage
    locks = deck.get("locks", [])
    if stage in locks:
        locks.remove(stage)
        save(deck)
    print(f"Unlocked: {stage}")


def cmd_next(args):
    deck = load()
    nxt = next((s for s in STAGES if not deck["stages"].get(s, {}).get("done")), None)
    if nxt:
        print(nxt)
    else:
        print("done")


def cmd_complete(args):
    deck = load()
    stage = args.stage
    if stage not in STAGES:
        print(f"Unknown stage: {stage}")
        sys.exit(1)
    deck["stages"][stage]["done"] = True
    deck["stages"][stage]["updated"] = str(date.today())
    if args.file:
        deck["stages"][stage]["file"] = args.file
    deck["last_stage"] = stage
    save(deck)
    print(f"Completed: {stage}")


def main():
    parser = argparse.ArgumentParser(description="Deck state manager")
    sub = parser.add_subparsers(dest="cmd")

    p_init = sub.add_parser("init")
    p_init.add_argument("--title", required=True)
    p_init.add_argument("--audience", default="team")
    p_init.add_argument("--mode", choices=MODES, default="full-deck")
    p_init.add_argument("--theme", choices=THEMES, default="generic")
    p_init.add_argument("--force", action="store_true")

    sub.add_parser("status")
    sub.add_parser("next")

    p_lock = sub.add_parser("lock")
    p_lock.add_argument("stage")

    p_unlock = sub.add_parser("unlock")
    p_unlock.add_argument("stage")

    p_complete = sub.add_parser("complete")
    p_complete.add_argument("stage")
    p_complete.add_argument("--file")

    args = parser.parse_args()
    if not args.cmd:
        parser.print_help()
        sys.exit(1)

    {"init": cmd_init, "status": cmd_status, "lock": cmd_lock,
     "unlock": cmd_unlock, "next": cmd_next, "complete": cmd_complete}[args.cmd](args)


if __name__ == "__main__":
    main()

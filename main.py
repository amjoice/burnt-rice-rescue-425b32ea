#!/usr/bin/env python3
"""Save the burnt rice: a three-step kitchen rescue, written as entry.txt."""

import os
from pathlib import Path


def rescue_steps():
    # Keep the burnt layer untouched: vent first, lift only the clean
    # rice above a buffer, then let bread absorb the remaining smoke.
    vent = "1. Off the heat, lid ajar to vent burnt steam; don't stir or scrape."
    lift = (
        "2. Spoon only pale top rice into a clean bowl, "
        "leaving a finger-thick buffer above the char."
    )
    absorb = (
        "3. Lay white bread on top, cover 10 minutes to drink the smoke, "
        "then fork-fluff: separate, fluffy, char-free."
    )
    return [vent, lift, absorb]


def resolve_destination():
    root = os.getenv("MAKEFUN_OUTPUT_DIR", "").strip()
    base = Path(root).expanduser() if root else Path("/output")
    return base.joinpath("entry.txt")


def render_entry():
    lines = rescue_steps()
    if len(lines) != 3:
        raise ValueError("the rescue must stay exactly three steps")
    return "".join(f"{line}\n" for line in lines)


def main():
    target = resolve_destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(render_entry())


if __name__ == "__main__":
    main()

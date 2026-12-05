"""What the rice cooker has been waiting to say, chosen by night log.

The cooker keeps a tally of what it has watched from the counter. The
line tied to the most-watched habit, with its turn saved for the end,
is the one it finally delivers.
"""

from pathlib import Path

# habit -> (times watched, line the cooker would say about it)
NIGHT_LOG = {
    "midnight snack": (
        412,
        "You whisper 'just a snack' at 2 a.m. like I am not the one "
        "keeping it warm.",
    ),
    "forgotten leftovers": (
        96,
        "The leftovers you keep forgetting have started asking about you.",
    ),
    "singing while cooking": (
        57,
        "Your singing is why the rice sticks; even I need something to hold on to.",
    ),
}


def pick_line():
    # Most-watched habit wins, but only lines in the cooker's own voice
    # ("I ...") with a concrete counter detail are eligible at all.
    eligible = {
        name: (count, line)
        for name, (count, line) in NIGHT_LOG.items()
        if " I " in line and any(ch.isdigit() for ch in line)
    }
    habit = max(eligible, key=lambda name: eligible[name][0])
    return eligible[habit][1]


def main():
    line = pick_line()
    assert 1 <= len(line) <= 140 and "\n" not in line
    folder = Path("/output") if Path("/output").is_dir() else Path("output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()

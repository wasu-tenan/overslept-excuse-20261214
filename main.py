#!/usr/bin/env python3
"""Write the funniest excuse for oversleeping to entry.txt.

The competition asks for exactly one line (1-120 characters, UTF-8)
in /output/entry.txt. The output directory can be overridden with
--output <dir> or the MAKEFUN_OUTPUT_DIR environment variable.
"""

import argparse
import os
from pathlib import Path

# The winning line, chosen by tournament from ten candidates and then
# tightened: a named wearable that mistakes deep sleep for death,
# mourns its owner, and politely silences the alarm. 99 characters.
ENTRY_LINE = (
    "My Fitbit declared me dead at 5:58, held a tiny funeral, "
    "and silenced my 6:30 alarm out of respect."
)


def resolve_output_dir(cli_value):
    """Pick the output directory: CLI flag, then env var, then /output."""
    if cli_value:
        return Path(cli_value)
    env_value = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_value:
        return Path(env_value)
    return Path("/output")


def main():
    parser = argparse.ArgumentParser(
        description="Write the oversleeping excuse to entry.txt."
    )
    parser.add_argument(
        "--output",
        metavar="DIR",
        default=None,
        help="directory to write entry.txt into "
        "(default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    args = parser.parse_args()

    output_dir = resolve_output_dir(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY_LINE + "\n", encoding="utf-8")
    print(f"Wrote {len(ENTRY_LINE)} characters to {entry_path}")


if __name__ == "__main__":
    main()

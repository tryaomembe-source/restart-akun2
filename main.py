"""Emit one brutally honest restart-required popup line.

The whole entry is a single sentence pretending to be the notification
nobody asked for: the update that simply cannot wait until after you
have saved anything, delivered at the exact moment your browser has
become a load-bearing structure of forty unsaved tabs.
"""

import os
from pathlib import Path

# Revised draft: the first version ended on a shrug, so the spare
# characters now buy two sharper details — the one tab that actually
# matters (the half-finished form) and the fake choice between
# restarting now or being nagged again in ten minutes, forever.
ENTRY_LINE = (
    "Restart required to install updates — yes, right now, while your "
    "40 unsaved tabs (including that half-finished form) hold your life "
    "together. [Restart Now] [Nag Me Again in 10 Minutes]"
)


def output_directory() -> Path:
    """Work out where the entry file belongs.

    The harness may point us somewhere specific through the
    MAKEFUN_OUTPUT_DIR environment variable; when it stays silent we
    fall back to the conventional /output folder.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def main() -> None:
    """Write the popup line to entry.txt, creating folders as needed."""
    target_dir = output_directory()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(ENTRY_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

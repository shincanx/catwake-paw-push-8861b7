"""Pushed Away Without Waking.

A panicked twin-bell alarm clock screams, rings, sweats and bangs its own
bell inches from a blissfully asleep orange cat -- which, without opening
its eyes, lazily pushes the clock's face away with one paw.

The artwork ships as catwake.png beside this file; the entry copies it to
entry.png in the output directory the harness provides.
"""

import os
import shutil
from pathlib import Path


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # the gate's 1 MiB cap


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "catwake.png"
    data = source.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise SystemExit(f"{source.name} is not a PNG")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"{source.name} is {len(data)} bytes, over the 1 MiB gate")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "entry.png")
    print(f"wrote entry.png ({len(data)} bytes) to {output_dir}")


if __name__ == "__main__":
    main()

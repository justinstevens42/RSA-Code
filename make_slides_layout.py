"""Store the slide layout inside a marimo deck, built from its cell names.

marimo's slides layout lists one entry per cell, in notebook order, so it has to
be rebuilt whenever cells are added or removed. The convention:

- a cell named ``frag_*`` is revealed step by step on the slide before it;
- every other cell with output starts a new slide;
- cells with no output (the hidden definitions and controls) are skipped
  automatically.

The layout is written into the notebook itself, as a data URI in its
``layout_file=`` argument, so the deck opens as slides wherever the single file
goes (molab, a download, any folder).

Run from this folder (the default deck is rsa_encryption.py):

    uv run python make_slides_layout.py [deck.py]
"""

import base64
import json
import re
import sys
from pathlib import Path

CELL_NAME = re.compile(r"^@app\.cell(?:\([^)]*\))?\s*\n(?:async\s+)?def (\w+)\(", re.M)
LAYOUT_ARG = re.compile(r'layout_file=(?:"[^"]*"|\((?:\s*"[^"]*")+\s*\))')


def main():
    name = sys.argv[1] if len(sys.argv) > 1 else "rsa_encryption.py"
    notebook = Path(__file__).parent / name
    source = notebook.read_text(encoding="utf-8")
    names = CELL_NAME.findall(source)
    cells = [{"type": "fragment"} if n.startswith("frag_") else {} for n in names]
    layout = {"type": "slides",
              "data": {"cells": cells, "deck": {"transition": "slide", "verticalAlign": "top"}}}
    encoded = base64.b64encode(json.dumps(layout, separators=(",", ":")).encode()).decode()
    chunks = "".join(f'        "{encoded[i:i + 64]}"\n' for i in range(0, len(encoded), 64))
    argument = f'layout_file=(\n        "data:application/json;base64,"\n{chunks}    )'
    updated, count = LAYOUT_ARG.subn(lambda _: argument, source)
    if count != 1:
        raise SystemExit(f"expected one layout_file= argument in {notebook.name}, found {count}")
    notebook.write_text(updated, encoding="utf-8", newline="\n")
    fragments = sum(1 for cell in cells if cell)
    print(f"{notebook.name}: layout for {len(cells)} cells ({fragments} fragments) stored inline")


if __name__ == "__main__":
    main()

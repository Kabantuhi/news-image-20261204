"""Entry point: build the 4 December 2026 world-news front page and write it
to /output/entry.png. No network access. Deterministic output.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from render import build


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    img = build()
    img.save(os.path.join(out_dir, "entry.png"), format="PNG")


if __name__ == "__main__":
    main()

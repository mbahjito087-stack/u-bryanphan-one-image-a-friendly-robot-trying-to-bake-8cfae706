#!/usr/bin/env python3
"""Serve the flour-dusted robot baker picture to the grader.

The artwork ships beside this file as entry.png; running the program
simply places a copy where the competition expects to find it.
"""

import os
import shutil


def picture_path():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def main():
    source = picture_path()
    if not os.path.isfile(source) or os.path.getsize(source) == 0:
        raise SystemExit("entry.png is missing or empty beside main.py")
    destination = "/output/entry.png"
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({os.path.getsize(destination)} bytes)")


if __name__ == "__main__":
    main()

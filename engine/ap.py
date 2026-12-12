#!/usr/bin/env python3
"""Điểm vào: python3 ap.py <doctor|pack|wp|fb|yt> ...  (xem --help)"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from ap.cli import main  # noqa: E402

if __name__ == "__main__":
    main()

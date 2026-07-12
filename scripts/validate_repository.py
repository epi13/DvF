#!/usr/bin/env python3
"""Compatibility wrapper for repository validation."""

from dvf.cli import main

raise SystemExit(main(["validate", "--strict"]))

#!/usr/bin/env python3
"""TUIHarness setup script."""

from setuptools import setup, find_packages

setup(
    name="tuiharness",
    version="0.1.0",
    packages=find_packages(include=["tuiharness", "tuiharness.*"]),
)

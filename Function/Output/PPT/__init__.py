# Copyright 2024-2026 dangngocmai60483-coder (https://github.com/dangngocmai60483-coder)
# Licensed under the Apache License, Version 2.0 — see LICENSE.
# Part of "Mck-ppt-design-skill" (McKinsey PPT Design Framework).
"""McKinsey PPT Design Framework — High-level Layout Function Library.

Usage:
    from PPT import MckEngine
    eng = MckEngine(total_slides=30)
    eng.cover(title='My Title', subtitle='Subtitle')
    eng.toc(items=[('1','Topic','Description'), ...])
    eng.save('output/my_deck.pptx')
"""
from .engine import MckEngine
from .constants import *

__version__ = '2.3.0'
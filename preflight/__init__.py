"""preflight — is your vibe-coded project ready to ship?

A zero-dependency static scanner that reads a codebase the way a senior
engineer skims it on day one: where's the dead weight, what's duplicated,
what's going to break in production, and what's missing before this can be
deployed as a real product.

Runs entirely offline. No LLM calls. Nothing leaves your machine.
"""
__version__ = "0.1.0"

from .checks import scan_project, Finding, ScanResult  # noqa: F401
from .report import render_markdown, render_terminal   # noqa: F401

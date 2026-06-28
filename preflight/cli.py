"""preflight CLI.

    preflight                 # scan the current directory
    preflight path/to/project # scan a project
    preflight demo            # build a deliberately messy demo project & scan it
    preflight . --json out.json --out report.md
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile

from . import __version__
from .checks import scan_project
from .report import render_markdown, render_terminal


def _make_demo_project() -> str:
    """A tiny, deliberately messy project so `preflight demo` shows real output."""
    root = tempfile.mkdtemp(prefix="preflight_demo_")
    pkg = os.path.join(root, "myapp")
    os.makedirs(pkg)
    w = lambda rel, s: open(os.path.join(root, rel), "w").write(s)
    w("myapp/__init__.py", "__version__ = '1.0.0'\n")
    w("myapp/main.py",
      "from . import utils\n\ndef run():\n    try:\n        utils.go()\n"
      "    except:\n        pass\n")
    w("myapp/utils.py", "def go():\n    return 1\n")
    w("myapp/old_helpers.py", "def forgotten():\n    return 'dead code'\n")
    w("myapp/final_v2.py", "x = 1\n")
    # the demo project deliberately contains a fake committed key so the
    # secrets check has something to find  (preflight:ignore on THIS line
    # only — the generated file itself must be flagged)
    w("config.py",
      "API_KEY = 'sk-" + "demo0" * 6 + "'\n")  # preflight:ignore
    w("setup.py", "version='1.2.0'\n")
    open(os.path.join(root, ".DS_Store"), "w").close()
    return root


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        prog="preflight",
        description="Scan a codebase the way a senior engineer skims it: "
                    "dead weight, duplication, slop, and what's missing "
                    "before it can ship. Offline, zero dependencies, no LLM.")
    ap.add_argument("path", nargs="?", default=".",
                    help="project directory to scan (or 'demo')")
    ap.add_argument("--out", default=None,
                    help="markdown report path "
                         "(default: preflight_report.md in the scanned dir)")
    ap.add_argument("--json", dest="json_path", default=None,
                    help="also write machine-readable JSON here")
    ap.add_argument("--quiet", action="store_true",
                    help="print only the score line")
    ap.add_argument("--fail-under", type=int, default=None, metavar="N",
                    help="exit nonzero if score < N (for CI gates)")
    ap.add_argument("--version", action="version",
                    version=f"preflight {__version__}")
    args = ap.parse_args(argv)

    target = args.path
    if target == "demo":
        target = _make_demo_project()
        print(f"Built a deliberately messy demo project at {target}\n")

    if not os.path.isdir(target):
        print(f"preflight: not a directory: {target}", file=sys.stderr)
        return 2

    result = scan_project(target)

    out_path = args.out or os.path.join(result.root, "preflight_report.md")
    try:
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(render_markdown(result))
        wrote = out_path
    except OSError as exc:
        wrote = None
        print(f"preflight: could not write report ({exc})", file=sys.stderr)

    if args.json_path:
        with open(args.json_path, "w", encoding="utf-8") as fh:
            json.dump(result.to_dict(), fh, indent=2)

    if args.quiet:
        print(f"{result.score}/100 — {result.grade}")
    else:
        print(render_terminal(result))
        if wrote:
            print(f"\n  Markdown report written to: {wrote}\n")

    if args.fail_under is not None and result.score < args.fail_under:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

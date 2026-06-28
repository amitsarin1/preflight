"""preflight analyzers — each must fire on its target pattern and stay quiet
on a clean tree."""
import os
import textwrap

import pytest

from preflight import scan_project
from preflight.checks import FileIndex, check_dead_modules, check_secrets


def make(tmp_path, files: dict) -> str:
    for rel, content in files.items():
        p = tmp_path / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(textwrap.dedent(content))
    return str(tmp_path)


CLEAN = {
    "README.md": "# proj\n",
    "LICENSE": "MIT\n",
    ".gitignore": "__pycache__/\n",
    "pyproject.toml": '[project]\nname = "proj"\nversion = "1.0.0"\n'
                      'dependencies = []\n',
    "proj/__init__.py": "from .core import run\n__all__ = ['run']\n",
    "proj/core.py": "def run():\n    return 1\n",
    "tests/test_core.py": "from proj import run\n\ndef test_run():\n"
                          "    assert run() == 1\n",
    ".github/workflows/ci.yml": "name: ci\n",
}


def checks_fired(result):
    return {f.check for f in result.findings}


# ── clean tree stays clean ────────────────────────────────────────────────────

def test_clean_project_scores_high(tmp_path):
    r = scan_project(make(tmp_path, CLEAN))
    assert r.score >= 90, [f.title for f in r.findings]
    assert "ship" in r.grade


# ── dead modules ──────────────────────────────────────────────────────────────

def test_dead_module_detected(tmp_path):
    files = dict(CLEAN)
    files["proj/forgotten.py"] = "def unused():\n    return 'dead'\n"
    r = scan_project(make(tmp_path, files))
    assert "dead_modules" in checks_fired(r)
    f = next(f for f in r.findings if f.check == "dead_modules")
    assert "proj/forgotten.py" in f.paths


def test_imported_module_not_flagged(tmp_path):
    r = scan_project(make(tmp_path, CLEAN))
    assert "dead_modules" not in checks_fired(r)


def test_relative_import_counts_as_alive(tmp_path):
    files = dict(CLEAN)
    files["proj/core.py"] = "from .helper import h\n\ndef run():\n    return h()\n"
    files["proj/helper.py"] = "def h():\n    return 1\n"
    idx = FileIndex(make(tmp_path, files))
    assert check_dead_modules(idx) == []


# ── secrets ───────────────────────────────────────────────────────────────────

def test_hardcoded_key_detected(tmp_path):
    files = dict(CLEAN)
    key = "sk-" + "abc123" * 4                       # built, not literal —
    files["proj/config.py"] = f'KEY = "{key}"\n'     # so self-scan stays clean
    r = scan_project(make(tmp_path, files))
    assert "secrets" in checks_fired(r)


def test_inline_ignore_suppresses_secret(tmp_path):
    files = dict(CLEAN)
    key = "sk-" + "abc123" * 4
    files["proj/config.py"] = f'KEY = "{key}"  # preflight:ignore\n'
    r = scan_project(make(tmp_path, files))
    assert "secrets" not in checks_fired(r)


def test_placeholder_key_ignored(tmp_path):
    files = dict(CLEAN)
    files["proj/config.py"] = '# set KEY = "sk-your-key-goes-here-example"\n'
    idx = FileIndex(make(tmp_path, files))
    assert check_secrets(idx) == []


def test_aws_and_private_key(tmp_path):
    files = dict(CLEAN)
    aws = "AKIA" + "ABCD1234EFGH5678"
    pem = "-----BEGIN RSA PRIVATE " + "KEY-----"
    files["deploy.sh"] = f"export AWS={aws}\n{pem}\n"
    r = scan_project(make(tmp_path, files))
    assert "secrets" in checks_fired(r)


# ── error handling ────────────────────────────────────────────────────────────

def test_bare_except_flagged(tmp_path):
    files = dict(CLEAN)
    files["proj/core.py"] = ("def run():\n    try:\n        return 1\n"
                             "    except:\n        return 0\n")
    r = scan_project(make(tmp_path, files))
    assert "bare_except" in checks_fired(r)


def test_swallowed_exception_flagged(tmp_path):
    files = dict(CLEAN)
    files["proj/core.py"] = ("def run():\n    try:\n        return 1\n"
                             "    except Exception:\n        pass\n")
    r = scan_project(make(tmp_path, files))
    assert "swallowed_exceptions" in checks_fired(r)


# ── duplication ───────────────────────────────────────────────────────────────

def test_copy_paste_between_files_flagged(tmp_path):
    body = "\n".join(f"    x{i} = compute({i}) + offset * {i}"
                     for i in range(30))
    files = dict(CLEAN)
    files["proj/core.py"] = f"def run():\n{body}\n    return x0\n"
    files["proj/core2.py"] = f"def run2():\n{body}\n    return x1\n"
    files["proj/__init__.py"] = "from .core import run\nfrom .core2 import run2\n"
    r = scan_project(make(tmp_path, files))
    assert "duplication" in checks_fired(r)


def test_identical_files_flagged(tmp_path):
    files = dict(CLEAN)
    same = "def thing():\n    return 42\n"
    files["proj/a.py"] = same
    files["proj/b.py"] = same
    files["proj/__init__.py"] = "from .a import thing\nfrom .b import thing as t2\n"
    r = scan_project(make(tmp_path, files))
    assert "identical_files" in checks_fired(r)


# ── version truth ─────────────────────────────────────────────────────────────

def test_version_mismatch_flagged(tmp_path):
    files = dict(CLEAN)
    files["setup.py"] = 'from setuptools import setup\nsetup(version="2.0.0")\n'
    r = scan_project(make(tmp_path, files))
    assert "version_mismatch" in checks_fired(r)


# ── junk + leftover names ─────────────────────────────────────────────────────

def test_junk_and_vibe_names(tmp_path):
    files = dict(CLEAN)
    files["proj/final_v2.py"] = "x = 1\n"
    root = make(tmp_path, files)
    open(os.path.join(root, ".DS_Store"), "w").close()
    r = scan_project(root)
    fired = checks_fired(r)
    assert "junk_files" in fired and "leftover_names" in fired


# ── ship essentials ───────────────────────────────────────────────────────────

def test_missing_essentials_flagged(tmp_path):
    r = scan_project(make(tmp_path, {
        "app.py": "import flask\nprint('hi')\n"}))
    fired = checks_fired(r)
    assert {"missing_readme", "missing_license",
            "missing_gitignore", "missing_tests"} <= fired
    assert "no_dependency_manifest" in fired


def test_undeclared_dependency_flagged(tmp_path):
    files = dict(CLEAN)
    files["proj/core.py"] = "import requests\n\ndef run():\n    return requests\n"
    r = scan_project(make(tmp_path, files))
    assert "undeclared_deps" in checks_fired(r)


def test_stdlib_imports_not_flagged(tmp_path):
    files = dict(CLEAN)
    files["proj/core.py"] = "import os, json, re\n\ndef run():\n    return os\n"
    r = scan_project(make(tmp_path, files))
    assert "undeclared_deps" not in checks_fired(r)


# ── oversized / syntax errors ─────────────────────────────────────────────────

def test_long_function_flagged(tmp_path):
    files = dict(CLEAN)
    files["proj/core.py"] = "def run():\n" + \
        "\n".join(f"    v{i} = {i}" for i in range(90)) + "\n    return v0\n"
    r = scan_project(make(tmp_path, files))
    assert "oversized_functions" in checks_fired(r)


def test_broken_python_flagged(tmp_path):
    files = dict(CLEAN)
    files["proj/broken.py"] = "def nope(:\n"
    r = scan_project(make(tmp_path, files))
    assert "syntax_errors" in checks_fired(r)


# ── scoring sanity ────────────────────────────────────────────────────────────

def test_messy_project_scores_lower_than_clean(tmp_path):
    clean_root = make(tmp_path / "clean", CLEAN)
    key = "sk-" + "abc123" * 4
    messy = {
        "app.py": ("import requests\n\ndef run():\n    try:\n"
                   "        return requests.get('x')\n"
                   "    except:\n        pass\n"),
        "config.py": f'KEY = "{key}"\n',
        "final_v2.py": "x = 1\n",
    }
    messy_root = make(tmp_path / "messy", messy)
    assert scan_project(clean_root).score > scan_project(messy_root).score


def test_scan_never_raises_on_weird_tree(tmp_path):
    root = tmp_path / "weird"
    root.mkdir()
    (root / "data.bin").write_bytes(b"\x00\xff" * 100)
    (root / "empty.py").write_text("")
    r = scan_project(str(root))
    assert isinstance(r.score, int)

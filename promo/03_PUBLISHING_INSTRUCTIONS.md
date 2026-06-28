# Publishing preflight — step by step (≈30 minutes)

## 0. Name check (2 min, do this first)
- Visit https://pypi.org/project/preflight/ — if it 404s, the name is free.
- If taken: pick a variant (e.g. `preflight-cli`, `shipready`), then
  find-and-replace the name across `pyproject.toml`, `README.md`, `promo/`,
  and the two launchers **before anything else**.

## 1. GitHub (10 min)
```bash
cd preflight/
git init && git add -A && git commit -m "preflight v0.1.0"
# create the repo on github.com (public, no auto-README), then:
git remote add origin https://github.com/<you>/preflight.git
git branch -M main && git push -u origin main
```
- Replace `<repo>` placeholders in README.md and promo/ with the real URL;
  commit and push again.
- Settings → enable Issues. Add topics: `code-quality`, `static-analysis`,
  `vibe-coding`, `ai-generated-code`, `python`.
- Releases → Draft new release → tag `v0.1.0`, title `v0.1.0`, paste the
  feature list from README's "What it checks" table.
- Confirm the CI badge goes green on the first push (the workflow also runs
  `preflight . --fail-under 75` — the repo gates itself).

## 2. PyPI (10 min)
```bash
python -m pip install build twine
python -m build
python -m twine check dist/*        # both must PASS
python -m twine upload dist/*       # needs a pypi.org account + API token
```
Verify in a clean venv:
```bash
python -m venv /tmp/t && /tmp/t/bin/pip install preflight-scan
/tmp/t/bin/preflight demo
```

## 3. Launch (see 01_LAUNCH_POSTS.md for the actual posts)
Order matters: Reddit r/vibecoding first (most forgiving, fastest feedback),
then r/SideProject / r/indiehackers variants, then Show HN only after the
repo has stars and at least one stranger's feedback is incorporated.

## 4. First-week maintenance
- Answer every issue within 24h — early responsiveness is the whole brand.
- Tag good first issues. The two known cosmetic self-findings (checks.py
  size/nesting) are perfect `good-first-issue` candidates.
- Collect "it found X in my project" stories — they're the next post.

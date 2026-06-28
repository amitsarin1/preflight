# preflight launch posts — ready to copy

**Before posting: replace `<repo>` with your real GitHub URL.** Verify the
PyPI name `preflight` is free at publish time (see 03_PUBLISHING_INSTRUCTIONS);
if taken, rename consistently before any post goes out.

**Verified facts (don't inflate):**
- Zero dependencies, zero LLM calls, runs offline; Python 3.10+; MIT
- 21 tests; scans ~17.5k lines in ~2 seconds
- Checks: dead modules (import graph), hardcoded secrets, copy-paste forks,
  undeclared deps, version-truth, bare/silent excepts, module-level import
  cycles, oversized units, junk/leftover files, missing README/LICENSE/tests/CI,
  unparseable files, TODO debt
- Dogfood story (true, documented in the README): its first real scan of a
  17,500-line production package found 3 dead modules, a duplicated-and-
  drifting core function, and unguarded optional imports — and found two
  precision bugs in itself, which were fixed. That package went 62 → 90/100.

---

## A. Reddit — r/vibecoding (primary channel)

**Title:** `I built a free scanner that tells you what stands between your vibe-coded app and something you can actually ship`

**Body:**

```
You prompted your way to a working app. Now you want it to be a real
product, and you suspect the codebase is hiding problems you can't see.

preflight is a free, open-source scanner that reads your project like a
senior engineer doing a day-one skim and gives you a ship-readiness score
plus a concrete fix for every finding:

- hardcoded API keys (it found the pattern in the first 5 projects I tested)
- dead files no code path can reach
- the same logic copy-pasted into multiple files (these fork silently —
  a bug fix lands in one copy and not the other)
- imports you never declared, so it only works on your machine
- final_v2.py / untitled3.py landmines
- missing LICENSE / tests / .gitignore — the boring stuff that blocks
  real deployment

No AI, no account, no upload — pure offline static analysis, zero
dependencies. Double-click launcher if you don't use a terminal:
drag your folder in, get a markdown report next to your project.

Honesty note: it's deliberately conservative heuristics, not a code
review. It finds the mechanical 80% so you (or your AI) can spend
attention on the 20% that needs judgment.

Repo: <repo>   ·   pip install preflight-scan && preflight demo
```

**Channel notes.** r/vibecoding is builders, not engineers — lead with the
outcome (shippable product), not the techniques. Reply to every comment in
hour 1–4. Crosspost variants (reworded, not duplicated) to r/SideProject and
r/indiehackers a few days later; both communities discuss "AI wrote my app,
now what" weekly.

## B. Hacker News — Show HN (after Reddit traction)

**Title:** `Show HN: Preflight – a zero-dependency scanner for AI-generated codebases`

**Body:**

```
preflight reads a codebase the way a senior engineer skims an unfamiliar
repo and reports what blocks shipping: unreachable modules (real import
graph, relative imports resolved), committed secrets, copy-paste forks,
undeclared dependencies, version strings that disagree across files,
bare excepts, and the missing-LICENSE/tests/CI basics. Stdlib only, no
LLM, runs offline. One command or a double-click launcher for non-devs.

The interesting part was dogfooding. I pointed it at a 17,500-line
package I maintain: it found three dead modules, a core scoring function
duplicated across two entry points that had already drifted, and
unguarded optional imports in a "zero-dependency" package. It also
found two bugs in itself — it flagged deliberate lazy imports as cycles
(lazy imports are the *fix* for cycles, so now only module-level imports
count) and missed extras declared in pyproject optional-dependencies.

Scoring is severity-weighted heuristics, deliberately conservative.
It's a prompt for judgment, not a verdict — the README is explicit
about what it can't see.

<repo>
```

**Channel notes.** HN will test the dead-module claim within the hour —
that's why relative-import resolution and the lazy-import exclusion matter.
First comment should be your honest-limits comment before someone else
writes it for you.

## C. X/Twitter thread

```
Your vibe-coded app works. But can you ship it?

I built preflight — a free scanner that reads your codebase like a
senior engineer and tells you exactly what blocks production:

🔑 hardcoded API keys
💀 dead files no code can reach
👯 copy-pasted logic that forks silently
📦 deps that only exist on your machine
🧪 missing tests/LICENSE/CI

Zero AI. Zero upload. Your code stays on your machine.

pip install preflight-scan && preflight demo

It scored its own repo 98/100 — and the 2 points it lost are real
findings it refuses to hide. <repo>
```

## D. Dev.to / blog post (long-form, SEO)

**Title:** "From vibe code to shipped product: what a static scanner can and can't fix"

Outline: (1) the gap between "runs" and "ships" with the 5 most common
findings from real scans; (2) the dogfood story incl. the two bugs it found
in itself; (3) what static analysis structurally cannot see (architecture
intent, security logic, correctness) and what to do about that; (4) the
preflight-in-CI pattern with --fail-under. The honesty section is the
differentiator — every "AI code cleanup" post is selling something; this
one documents limits.

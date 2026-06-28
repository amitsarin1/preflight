# preflight — outreach targets + templates

## Who has this problem (verified channels, 2026-06)

The "vibe-code cleanup" market is real and growing — agencies now sell it as
a service (Callstack "AI Vibe Coding Cleanup", MITRIX, Belitsoft all market
cleanup-specialist offerings). preflight is the free, self-serve first step
those agencies charge for. That framing is the outreach.

**Communities (post + reply, in priority order):**

1. **r/vibecoding** — the core audience; "my codebase is a mess" posts are
   weekly. Search "mess", "spaghetti", "production", "launch" sorted by new;
   reply to fresh posts with the launcher link + one specific thing it would
   catch in their situation.
2. **r/SideProject, r/indiehackers** — "built with AI, want to launch"
   threads; lead with the ship-readiness score.
3. **r/cursor, r/ChatGPTCoding, r/ClaudeAI** — users iterating with AI tools;
   angle: "run this between AI sessions so the slop doesn't compound; paste
   the report back into your AI as a fix-list."
4. **r/learnprogramming** — beginners who shipped something; be extra gentle,
   educational angle only.

**Individuals to contact (find them fresh, they expire fast):**
- Authors of the week's "I built X with AI in N days" launch posts on
  r/SideProject / Product Hunt / X — congratulate, then offer a free scan
  report as a reply or DM (template B).
- People asking "how do I clean up AI code" in any thread above (template A).

## Named shortlist (verified 2026-06-11 — re-check before contacting)

**Writers/amplifiers already covering exactly this problem** — they need a
free tool to point readers at; offer preflight for their next piece
(template C framing, no payment, just "your readers can run this today"):

| Who | What they published | Angle |
|---|---|---|
| "Civil Learning" (Medium, *Coding Nexus*) | ["The Prompt That Actually Fixes Your AI-Generated Code"](https://medium.com/coding-nexus/the-prompt-that-actually-fixes-your-ai-generated-code-289d20a0be6d) (Apr 2026) | their fix is a prompt; preflight's report is the *input* that makes that prompt concrete — natural follow-up piece |
| MITRIX blog team | ["From vibe code to clean code"](https://mitrix.io/blog/from-vibe-code-to-clean-code-how-to-fix-ai-generated-projects-before-launch/) + cleanup-specialists piece | agency selling cleanup; preflight = their free triage step |
| Callstack | [AI Vibe Coding Cleanup service page](https://www.callstack.com/services/ai-vibe-coding-cleanup) | same partnership angle — score < 60 → talk to them |
| Belitsoft | [Vibe-coding limits piece](https://belitsoft.com/vibe-coding-software-development/vibe-coding-limits) | quoted "cleanup specialists on the rise" — offer the tool + a stat from real scans |
| smart-webtech | [Vibe Coding Cleanup guide](https://smart-webtech.com/blog/vibe-coding-cleanup-the-guide-to-vibe-code-fixing-and-refactoring/) | SEO-hungry guide writers add tools that earn links |

**Developer targets:** unlike Foreman (whose sufferers file GitHub
issues), preflight's audience posts in fast-moving Reddit threads that go
stale in days. So the shortlist is a *standing search*, not a fixed list —
the day you launch, pull the 5 newest matching posts from:
- r/vibecoding sorted by new: search `mess`, `spaghetti`, `production`, `launch`
- r/SideProject + r/indiehackers: search `built with AI`, `vibe coded`
- X: search `"vibe coded" (mess OR refactor OR production)`

Reply with template A within hours of their post — recency beats volume.
Also cross-link: every Foreman Tier-1 contact (see
`Foreman/launch/07_OUTREACH_TARGETS.md` — @arjunprabhulal,
@ehansis, etc.) is building agent systems in Python and is a natural
preflight user too. One relationship, two tools.

## Template A — reply to someone asking for cleanup help

```
Ran into the same wall. Before paying anyone or doing a big manual pass,
run preflight on it — free/open-source scanner, no upload, your code stays
local. It finds the mechanical stuff first: dead files, copy-pasted logic,
hardcoded keys, deps that only exist on your machine, missing
LICENSE/tests. Takes ~10 seconds and writes a markdown report with a fix
for each finding.

pip install preflight-scan && preflight your-project/
(or a double-click launcher in the repo if you don't use terminals)

A useful trick: paste the report into your AI assistant as a to-do list —
"fix these in order" works far better than "clean up my code."

<repo>
```

## Template B — DM to a fresh "I built this with AI" launcher

```
Hey — saw [their app] on [where]. Congrats on shipping, [specific genuine
observation about it].

I maintain a free scanner (preflight) that checks AI-built codebases for
the things that bite after launch: committed API keys, dead files,
copy-paste forks, undeclared deps. Takes 10 seconds, runs offline,
MIT-licensed, nothing leaves your machine.

If you run it on [app] I'd love to hear the score — collecting honest
feedback from real launched projects right now, and "it missed X" is the
most useful thing you could tell me. No catch.

<repo>
```

## Template C — the cleanup agencies (partnership, later)

The agencies selling cleanup services need a triage tool. Offer preflight as
their free top-of-funnel ("run this; if your score is under 60, talk to
us") — costs you nothing, gets distribution. Only after the repo has stars.

## Cross-promotion with Foreman

Same buyer, adjacent problems, both MIT: preflight cleans the *code* your
AI wrote; Foreman monitors the *agents* writing it. Each README can
link the other once both are published ("If your problem is the agents, not
the code: …"). One combined story for a blog post: "shipping AI-built
software needs two safety nets."

## Cadence

Week 0: publish (03_PUBLISHING_INSTRUCTIONS.md). Week 1: r/vibecoding post
+ 5 template-A replies. Week 2: r/SideProject + r/indiehackers variants,
start template-B DMs (3/week, personalized). Week 3+: Show HN once you have
a real user quote. Always reply-first culture: the product is the report;
the report screenshots itself.

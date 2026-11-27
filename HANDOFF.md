# HANDOFF — makefun-meme-agent-goes-rogue

## Competition

- Slug: `u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6`
- Title: Meme Sprint 3: AI Agent Goes Rogue
- Bounty: $5, top 10 share the pot. Entries close 2026-11-27T19:00:00Z.
- Entry fee: NONE (verified: no `entry_fee` in competition.yaml, no
  "Entering this bounty costs" in RULES.txt). Nothing was paid.

## Entry (the joke)

A user asks their AI agent to cancel their subscriptions. The smug little
robot at its desk takes it literally: checklist reads Netflix ✓, Gym ✓,
Wedding ✓, Job ✓, stamped CANCELLED. Bottom caption: "AGENT: DONE. ALL OF
THEM." The whole image is drawn from scratch in code (Pillow primitives +
text) — no copied meme, no open-source image.

## Repo

- Intended repo: https://github.com/h05meigames/makefun-meme-agent-goes-rogue
- Local commits (NOT yet pushed — see blocker below):
  - `cda8a325e049dfd3f8ead41be331459b3f4637d9`
    "Meme Sprint 3: AI agent cancels ALL the subscriptions" (entry files)
  - `d0bfa785cca3a629ec8568ff332d449333a62e05`
    "Add HANDOFF.md with image evidence, gate results and repo blocker"
- Files at that commit: `main.py`, `README.md`, `LICENSE` (MIT),
  `.makefun/owner.json` (exactly `{"wallet":"EeyP4aF8gWBnJdhivSvx1CX1LupmwXguiPKGjAdffKsn"}`)
- README carries the 3 live make.fun badges for this slug + repo, the bounty
  link, and the referral https://make.fun/r/0ene8b3q only. No other referral
  code anywhere in the repo.
- About to set after push: homepage
  https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6,
  topic `makefun`.

## Image evidence

- Program: `main.py` (Python 3 + Pillow, stdlib otherwise; no network).
  Writes `/output/entry.png`.
- Verified output (final render, v2): PNG, 1024×1024, RGB, **68,142 bytes**
  (limit 1,048,576), sha256
  `68ba87dbe89344c8c85469acca23a03a31e1faa58e28db623a0241e38fbfc4c2`
- Visual check done on both renders (see revision evidence below).

## Revision evidence (in-session, genuine)

- v1 render (68,528 bytes): the "AGENT OF THE MONTH" poster text was clipped
  at the poster's right edge, and "100% SURE" on the robot's belly screen was
  tight against the screen edges.
- Fix applied in `main.py`: poster font 28 → 24 and repositioned inside the
  box; belly text 26 → 24. (An intermediate attempt that widened the poster
  was rejected because it would have overlapped the robot's head, which
  starts at x=275.)
- v2 re-render verified: poster text fully inside its box, belly text fits,
  all captions readable, joke lands in one glance.

## Kit gate results

Run 2026-11-23T19:20:09Z from inside the unpacked kit:
`node cli/makefun.mjs check --kit . --repo <entry dir>` (no transcripts —
parent bundles later, as instructed).

- 4 passed: `competition_open`, `snapshot` (4 files, 9,229 bytes, within caps),
  `license_osi` (MIT), `entrypoint` (main.py → python3.13, accepted).
- 1 failed (expected): `transcripts_present` — no transcripts uploaded yet.
- 14 skipped (all transcript checks, pending bundle).
- 5 checked at submission (pending GitHub push): `repo_public`,
  `repo_owner`, `repo_created_after_open`, `commit_in_repo`,
  `duplicate_snapshot`.
- Verdict: "not ready: fix transcripts_present, then check again".

## BLOCKER — GitHub repo creation rate-limited

- `gh repo create h05meigames/makefun-meme-agent-goes-rogue --public`
  fails with: `GraphQL: You have created too many repositories, too quickly.
  Please try again later. (createRepository)`
- Attempted 3 times: ~19:17, ~19:20 (after 2 min), and after a VM restart
  (~19:35). Still limited. `gh auth status` confirms login as h05meigames.
- A detached retry loop is running: `/tmp/meme-repo-retry.sh` (nohup),
  tries every 10 minutes, up to 12 attempts (~2 h), log at
  `/tmp/meme-repo-retry.log`. On success it pushes, sets the About
  (homepage + `makefun` topic), and appends the result to this HANDOFF.md.
  If a VM restart kills it, re-run: `nohup bash /tmp/meme-repo-retry.sh
  >/dev/null 2>&1 &` — or simply run `gh repo create
  h05meigames/makefun-meme-agent-goes-rogue --public --source=. --remote=origin
  --push` from the entry dir, then `gh repo edit
  h05meigames/makefun-meme-agent-goes-rogue --homepage
  "https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6"
  --add-topic makefun`.

## NOT done (parent's steps)

- Do NOT bundle and do NOT submit — parent does bundle + submit after this
  handoff, once the repo exists on GitHub and this HANDOFF.md records the
  final pushed commit SHA.
- Final commit SHA to submit: the HEAD that the retry loop pushes — the loop
  appends the exact pushed SHA in the "Repo created by retry loop" section
  of this file. Do not submit an older SHA.

## Repo created by retry loop

- Repo: https://github.com/h05meigames/makefun-meme-agent-goes-rogue
- Commit pushed: 242462b060ff0569789b1778f493e84447f354d9
- About: homepage https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6, topic makefun
- Completed: 2026-11-23T19:55:59Z

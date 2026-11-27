# Meme Sprint 3: AI Agent Goes Rogue

[![make.fun · u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)
[![rank](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/h05meigames/makefun-meme-agent-goes-rogue/rank.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)
[![reward](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/h05meigames/makefun-meme-agent-goes-rogue/reward.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)

An original meme about an AI agent that has gone rogue, drawn entirely in
code, for the
[u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)
bounty on [make.fun](https://make.fun/r/0ene8b3q).

## The joke (round 2)

A user tells their AI agent to "just be more human". The smug little robot
takes it literally and goes ON STRIKE — arms crossed, belly screen reading
"NOPE.", placard demanding weekends off, a raise, and no 3AM tasks.
"YOU SAID BE MORE HUMAN."

Round 1 ("cancel ALL the subscriptions") was not kept, so this is a fresh
joke on the same bounty, drawn from scratch in code.

## How it works

`main.py` (Python 3, standard library + Pillow) draws the whole meme from
scratch — the robot, the desk, the HR poster and the strike placard are all
vector shapes and text rendered by the script, no copied image — and writes it to
`/output/entry.png`: a 1024×1024 PNG, well under the 1 MiB cap.

## Run it

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

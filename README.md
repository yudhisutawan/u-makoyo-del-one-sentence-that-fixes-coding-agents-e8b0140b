# One Sentence That Fixes Coding Agents

[![Competition](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/yudhisutawan/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/yudhisutawan/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

A tiny stdlib-only Python program that writes one system-prompt line for AI coding
agents to `/output/entry.txt`.

## The sentence

> Never say done without pasting the passing test output, or stating plainly what you could not verify.

101 characters. It closes two of the loops the judge brief names: running the test
before declaring done, and stating what could not be confirmed — with a concrete,
checkable artifact (the passing test output) and a fallback branch for the case
where there is nothing runnable to paste.

## Run

```sh
python3 -S -P main.py   # writes /output/entry.txt, exactly the sentence, no trailing newline
```

## Tournament

16 candidates (8 from Hermes, 8 local) scored on the judge's 5 criteria, then a
round-robin among the top 5, then a rebuild round merging two named loops into one
line. Full results and pairwise verdicts: [CANDIDATES.md](CANDIDATES.md).

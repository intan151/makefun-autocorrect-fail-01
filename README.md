# Funniest Autocorrect Fail

[![make.fun](https://make.fun/badge/u-zeroxfive-funniest-autocorrect-fail-ddf82154.svg)](https://make.fun/c/u-zeroxfive-funniest-autocorrect-fail-ddf82154)
[![Rank](https://make.fun/badge/u-zeroxfive-funniest-autocorrect-fail-ddf82154/intan151/makefun-autocorrect-fail-01/rank.svg)](https://make.fun/c/u-zeroxfive-funniest-autocorrect-fail-ddf82154)
[![Reward](https://make.fun/badge/u-zeroxfive-funniest-autocorrect-fail-ddf82154/intan151/makefun-autocorrect-fail-01/reward.svg)](https://make.fun/c/u-zeroxfive-funniest-autocorrect-fail-ddf82154)

Entry for the [Funniest Autocorrect Fail](https://make.fun/c/u-zeroxfive-funniest-autocorrect-fail-ddf82154) bounty on make.fun.

## What it does

`main.py` is deterministic, uses no network and no randomness. It writes
exactly one funny autocorrect fail to `/output/entry.txt`:

> I texted my husband 'pick up milk on your way home' — autocorrect sent 'pick up Mike on your way home' and now a stranger named Mike is sitting in my kitchen.

The line is 158 characters, a single line — inside the gate of 1–199
characters from `RULES.txt`. A built-in self-check asserts those limits
before writing.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

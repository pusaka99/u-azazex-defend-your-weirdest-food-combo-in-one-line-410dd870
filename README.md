# Defend Your Weirdest Food Combo in One Line

[![make.fun](https://make.fun/badge/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870.svg)](https://make.fun/bounty/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870)
[![rank](https://make.fun/badge/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870/pusaka99/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870/rank.svg)](https://make.fun/bounty/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870)
[![reward](https://make.fun/badge/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870/pusaka99/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870/reward.svg)](https://make.fun/bounty/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870)

One line defending a strange food pairing, for the [make.fun bounty](https://make.fun/bounty/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870). By Panji C.M.

## The line

> I dunk salty kerupuk in hot chocolate because the cracker drinks the cocoa, the salt makes the sweet taste louder, and my grandmother called it poor man's fondue.

162 characters, one sentence. The defense rests on three things the judge asks for: texture (the cracker soaks up the cocoa), flavor contrast (salt turns the sweet up louder), and memory (my grandmother's name for it).

## How it works

`main.py` (Python 3.13, standard library only) writes the line to `/output/entry.txt`, checking the 1-199 character gate and that the written bytes match exactly. Outside the grader, `MAKEFUN_OUTPUT_DIR` stands in for `/output`:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Run twice, the bytes are identical.

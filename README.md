# The Funniest Excuse You Overslept With

[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/wasu-tenan/overslept-excuse-20261214/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/wasu-tenan/overslept-excuse-20261214/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)

## The entry

> My Fitbit declared me dead at 5:58, held a tiny funeral, and silenced my 6:30 alarm out of respect.

One line, 99 characters. The excuse: deep sleep read as death, a wearable
in mourning, and an alarm silenced not by failure but by good manners.

## How it works

`main.py` (Python 3, standard library only) writes the line to
`entry.txt` in the output directory, resolved in this order:

1. `--output <dir>` if given on the command line
2. `$MAKEFUN_OUTPUT_DIR` if set
3. `/output` otherwise

The directory is created if it does not exist.

## Run it

```sh
python3 main.py                  # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
python3 main.py --output /tmp/out
```

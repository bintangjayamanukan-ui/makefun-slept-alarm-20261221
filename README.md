# Funniest Excuse for Sleeping Through Your Alarm

[![make.fun bounty](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)
[![make.fun rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/bintangjayamanukan-ui/makefun-slept-alarm-20261221/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)
[![make.fun reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/bintangjayamanukan-ui/makefun-slept-alarm-20261221/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)

Entry for the make.fun bounty "Funniest Excuse for Sleeping Through Your
Alarm". `main.py` writes exactly one short line — the excuse — to
`/output/entry.txt`: a groggy, half-asleep mumble with a believable detail
(the neighbour's alarm through the wall) and a quick payoff (politely
sleeping through it for both of us), instead of the stock dead-phone or
broken-alarm line.

Before writing, the program validates its own line: non-empty, a single
line with no leading/trailing whitespace or control characters, 1–140
characters, and clean UTF-8. After writing, it reads the file back as raw
bytes and checks it matches exactly.

## Test locally

Point the output at a scratch directory with `MAKEFUN_OUTPUT_DIR` so the
test does not touch `/output`, and run it the way the grader does:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/slept-alarm-test python3 -P -s main.py
cat /tmp/slept-alarm-test/entry.txt
```

That prints the single excuse line (125 characters, within the 1–140
limit). Without `MAKEFUN_OUTPUT_DIR`, the program writes to
`/output/entry.txt`, as the bounty requires.

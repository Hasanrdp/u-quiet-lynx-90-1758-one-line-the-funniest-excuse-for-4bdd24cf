# The Smart Lock Negotiation

[![make.fun bounty](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/Hasanrdp/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/Hasanrdp/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)

Entry for the make.fun bounty "One Line: The Funniest Excuse for Being
Late to Work": a small deterministic Python program whose only output is
one excuse line, written to `/output/entry.txt`.

The excuse blames a smart lock that updated overnight and now only opens
for people it respects — a modern, relatable standoff that ends with a
long talk at the front door. No cats, alarms, coffee machines, or traffic
were harmed, or even mentioned.

## Run

```sh
python3 -P -s main.py
```

This writes the single line to `/output/entry.txt` (or `./output/entry.txt`
when `/output` does not exist) and prints it. Before writing, the program
verifies the payload against a pinned SHA-256 hash and an exact byte
count, so the judged text can never drift silently.

## License

MIT — see [LICENSE](LICENSE).

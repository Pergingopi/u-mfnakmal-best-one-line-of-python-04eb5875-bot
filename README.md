# Best One Line of Python — the Luhn checksum in one expression

[![make.fun](https://make.fun/badge.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python that validates a card number with the Luhn
algorithm — the checksum that is normally a small function with a loop,
compressed into a single generator expression.

## The entry

> print(sum(sum(map(int,str(int(d)*(2 if i%2 else 1))))for i,d in enumerate(str(4532015112830366)[::-1]))%10==0)

110 characters. It doubles every second digit from the right, adds the
digits of each product, and checks the total is a multiple of ten. Run
as written it prints `True` for the valid test number
4532015112830366 and `False` for 4532015112830367 — a real algorithm
doing a real job, not a stunt.

## How it works

`main.py` assembles the line from its two stored halves, gates it
against the 1–500 character rule, then publishes it as `entry.txt`
in the output directory given on the command line (default
`/output`). It empties only the contents of that directory, never the
directory itself, and writes the file with mode `0644` so the grader
can read it.

## Run it

```sh
python3 main.py /tmp/python-out
cat /tmp/python-out/entry.txt
python3 -c "$(cat /tmp/python-out/entry.txt)"
```

## Bounty

- Competition: [Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
- Prize: $2 (1st place only), escrowed
- Closes: 7 December 2026, 15:10 WIB
- Result: ~29 December 2026, 19:10 WIB

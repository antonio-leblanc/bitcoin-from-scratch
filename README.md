# bitcoin-from-scratch

Learning how Bitcoin works by building a tiny version of it in Python, one concept at a time.

Not production code, not a cryptocurrency. Just the ideas, small enough to read in one sitting.

## Setup

```bash
uv sync
uv run pytest
```

## Lessons

Each lesson has a module in `src/bitcoin_from_scratch/`, tests in `tests/` and my own notes in `notes/`.

| # | Lesson | Question | Status |
|---|---|---|---|
| 01 | [Hash](notes/01-hash.md) | How do you seal a piece of data? | in progress |
| 02 | Chain | How do you link blocks so nobody can change the past? | |
| 03 | Proof of work | Why is cheating expensive? | |
| 04 | Keys & signatures | How do I prove a coin is mine? | |
| 05 | Transactions (UTXO) | How do you spend, get change and pay a fee? | |
| 06 | Merkle tree | How does one block summarize thousands of transactions? | |
| 07 | Network (optional) | What happens when two miners disagree? | |

## Resources

- [Blockchain 101 — A Visual Demo](https://andersbrownworth.com/blockchain/) by Anders Brownworth
- [But how does bitcoin actually work?](https://www.youtube.com/watch?v=bBC-nXj3Ng4) by 3Blue1Brown
- [Bitcoin whitepaper](https://bitcoin.org/bitcoin.pdf)

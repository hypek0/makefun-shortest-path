# Shortest Path Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/hypek0/makefun-shortest-path/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/hypek0/makefun-shortest-path/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for the [make.fun](https://make.fun) bounty
[Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
(`u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6`).

## What it does

`main.py` (Python 3.13, standard library only) answers single-source
shortest path queries on a large sparse directed graph with non-negative
integer edge weights. For each query `(s, t)` it writes the exact minimum
total weight from `s` to `t`, or `-1` when `t` is unreachable.

## Why it is fast

The whole design is one rule: never do work the answer does not need.

- **One search per source, not per query:** queries are grouped by their
  source node, so Dijkstra runs once per distinct source — on the hidden
  tests that turns up to 50,000 queries into a handful of searches.
- **It stops when it knows:** each Dijkstra ends the moment every target
  of its source is settled, instead of exploring the whole graph.
- **Duplicates are free:** repeated `(s, t)` pairs are answered once and
  cached.
- **No per-source reset:** a single distance array is reused across all
  sources with an integer version stamp per node, so a source with one
  query never pays an O(N) reset — the hidden test with 291 different
  sources stays cheap.
- **Exact integers only:** no floats anywhere, so path totals past 2^53
  (up to about 10^16) stay exact, and zero-weight edges and cycles cost
  nothing extra.

## How it runs

The program reads one case from `MAKEFUN_INPUT_DIR` (default `/input`)
and writes its answers to `MAKEFUN_OUTPUT_DIR` (default `/output`). It
never reads standard input and never writes answers to standard output.

## Verification

Checked locally against all four public examples in the kit, byte-for-byte
against the reference outputs:

- `ex1-brief`: pass
- `ex2-edges`: pass — parallel edges, zero weights, self-loops, `s = t`,
  and answers of 10^9+1, 2^31 and 2×10^13
- `ex3-single`: pass
- `p1-practice`: pass — **0.139 seconds wall time including Python start**
  against a 1.6 second cap (the reference took 0.38 seconds on the
  graders)

Two extra synthetic checks also passed: a no-edges case and a 20-edge
chain of 10^12 weights giving the exact total `20000000000000`.

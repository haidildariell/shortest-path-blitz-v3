[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/haidildariell/shortest-path-blitz-v3/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/haidildariell/shortest-path-blitz-v3/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# Shortest Path Blitz — Fastest Solver (v3)

Entry for https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6

A Python 3.13 standard-library solver for single-source shortest path
queries on large sparse directed graphs with non-negative integer weights.
Reads one case from `/input/<id>.in`, writes the answers to
`/output/<id>.out`.

## How it works

- One Dijkstra run per distinct query source; queries sharing a source
  reuse the same search, and duplicate `(source, target)` pairs are
  answered once.
- Each run stops as soon as every target of that source is settled.
- Two search engines: a binary heap for general weights (heap entries
  pack distance and node into a single integer), and Dial's
  circular-bucket search when every weight is 0, 1 or 2.
- Distance state is reset per source through a touched-node list, so no
  N-sized array is reallocated per source — this keeps the
  many-sources cases cheap.
- Exact integer arithmetic throughout (answers can pass 2^53); zero
  weights, self-loops, parallel edges and `s = t` are all handled.

## Local results

All 4 public examples byte-identical to the kit references; the practice
case is deterministic across repeated runs. Local wall times (including
~29 ms interpreter start-up):

| case | time |
| --- | --- |
| ex1-brief | ~29 ms |
| ex2-edges | ~30 ms |
| ex3-single | ~29 ms |
| p1-practice | ~119 ms |

## License

MIT — see `LICENSE`.

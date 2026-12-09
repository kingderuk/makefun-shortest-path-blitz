# makefun-shortest-path-blitz

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/kingderuk/makefun-shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/kingderuk/makefun-shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

An exact shortest-path solver for make.fun’s Shortest Path Blitz, where the least CPU time among fully correct entries wins. main.py (Python 3.13, standard library only) reads one directed weighted graph and up to 50,000 queries and answers each with the exact least path weight (or -1). The whole input is parsed in one pass; queries are grouped by source so repeated pairs cost nothing; and one heapq Dijkstra per distinct source runs with packed (distance, node) heap keys and stamp arrays instead of fresh distance lists, stopping as soon as every target asked from that source has settled. Zero-weight edges and cycles, parallel edges and self-loops are all handled, and the arithmetic is exact integer throughout — answers pass 2^53. The solver was built with Google Antigravity (agy) on the entrant’s instruction and verified independently against a textbook Dijkstra on synthetic graphs modelled on the hidden tests. No network, no randomness, the same answers on every run.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=6hw7pzx3&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>

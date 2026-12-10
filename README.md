# u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6-20261210

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/mytlyy0745/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6-20261210/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/mytlyy0745/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6-20261210/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Fast exact shortest-path solver in Python 3.13 (standard library only), built for the make.fun bounty "Shortest Path Blitz: Fastest Solver Wins". It reads one case from `/input/<id>.in` and writes the least total weight per query to `/output/<id>.out`, or -1 when the target is unreachable.

How it works: queries are grouped by source, each distinct source gets one Dijkstra run (binary heap, exact integers — path weights reach ~1e16, past float precision), and a run stops as soon as every target asked from that source is settled. Parallel edges are collapsed to the lightest per pair; s == t answers 0 without a search.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=89k0z65b&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>

"""Shortest Path Blitz solver — Dijkstra once per distinct query source.

Reads the case from /input/<id>.in, writes one answer per query (in input
order) to /output/<id>.out. Exact integer arithmetic throughout: path
weights reach ~1e16, past what a 64-bit float holds exactly.

Method
------
* Queries are grouped by source; each distinct source gets exactly one
  Dijkstra run, and the run stops as soon as every target asked from that
  source is settled (popped from the heap with its final distance).
* Parallel edges are collapsed to the lightest one per (u, v) pair while
  building the adjacency lists, so a heap relaxation never re-does work a
  heavier parallel edge would only repeat.
* s == t answers 0 without any search (a zero-weight cycle through s must
  not change it); unreachable targets answer -1.

The inner loop is kept tight on purpose: the whole run is timed against a
1.65 s cap per hidden test, and this program's only work is parsing,
one Dijkstra per source, and writing the answers.

Complexity: O((reach) log V) per source, where reach is the nodes/edges
reachable from that source; memory O(N + M + Q).
"""

import heapq
from os import listdir

INF = 1 << 62  # larger than any possible path weight (<= ~5e4 * 1e12)


def solve() -> None:
    name = listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]

    # Adjacency: dict per node collapses parallel edges to the lightest.
    adj = [dict() for _ in range(n)]
    i = 3
    for _ in range(m):
        u, v, w = nums[i], nums[i + 1], nums[i + 2]
        i += 3
        d = adj[u]
        old = d.get(v)
        if old is None or w < old:
            d[v] = w
    # Plain (neighbour, weight) lists from here on: the hot loop unpacks
    # them directly, with no dict lookup per relaxation.
    adj = [list(d.items()) for d in adj]

    # Group queries by source; s == t is answered at once.
    ans = [0] * q
    by_source = {}
    for qi in range(q):
        s, t = nums[i], nums[i + 1]
        i += 2
        if s == t:
            ans[qi] = 0
        else:
            group = by_source.get(s)
            if group is None:
                by_source[s] = [(t, qi)]
            else:
                group.append((t, qi))

    heappush = heapq.heappush
    heappop = heapq.heappop

    for s, queries in by_source.items():
        # targets: target node -> query indices asking for it
        targets = {}
        for t, qi in queries:
            lst = targets.get(t)
            if lst is None:
                targets[t] = [qi]
            else:
                lst.append(qi)
        need = len(targets)

        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        while heap:
            du, u = heappop(heap)
            if du != dist[u]:
                continue  # stale heap entry
            hit = targets.pop(u, None)
            if hit is not None:
                for qi in hit:
                    ans[qi] = du
                need -= 1
                if need == 0:
                    break
            for v, w in adj[u]:
                nd = du + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))
        # Any target never settled is unreachable from s.
        if need:
            for qlist in targets.values():
                for qi in qlist:
                    ans[qi] = -1

    with open("/output/" + name[:-2] + "out", "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    solve()

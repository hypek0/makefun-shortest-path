#!/usr/bin/env python3
"""Shortest Path Blitz: fastest single-source shortest path solver.

Reads one case from MAKEFUN_INPUT_DIR (default /input) and writes its
answers to MAKEFUN_OUTPUT_DIR (default /output). Exact integer
arithmetic throughout -- no floats, so answers past 2**53 stay exact.

Method: group queries by source, run Dijkstra once per distinct source,
stop as soon as every target of that source is settled, cache duplicate
(s, t) pairs, and reuse one distance array across sources with
version stamps so no O(N) reset is ever paid per source.
"""

import os
from heapq import heappop, heappush


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    in_name = None
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        return
    stem = in_name[:-3]

    with open(os.path.join(in_dir, in_name), "rb") as fh:
        data = fh.read()
    nums = iter(map(int, data.split()))
    n = next(nums)
    m = next(nums)
    q = next(nums)

    adj = [[] for _ in range(n)]
    append = list.append
    for _ in range(m):
        u = next(nums)
        v = next(nums)
        w = next(nums)
        append(adj[u], (v, w))

    # Group queries by source; within a source, by target (dedup).
    by_src = {}
    for i in range(q):
        s = next(nums)
        t = next(nums)
        tgt = by_src.get(s)
        if tgt is None:
            by_src[s] = {t: [i]}
        else:
            lst = tgt.get(t)
            if lst is None:
                tgt[t] = [i]
            else:
                lst.append(i)

    answers = ["-1"] * q

    dist = [0] * n
    stamp = [0] * n
    cur = 0

    for s, targets in by_src.items():
        # A query from a node to itself is always 0.
        if s in targets:
            for i in targets[s]:
                answers[i] = "0"
            if len(targets) == 1:
                continue
            del targets[s]

        cur += 1
        dist[s] = 0
        stamp[s] = cur
        heap = [(0, s)]
        push = heappush
        pop = heappop
        remaining = set(targets)
        while heap and remaining:
            d, u = pop(heap)
            if stamp[u] != cur or dist[u] != d:
                continue
            if u in remaining:
                remaining.discard(u)
                for i in targets[u]:
                    answers[i] = str(d)
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = d + w
                if stamp[v] != cur or nd < dist[v]:
                    dist[v] = nd
                    stamp[v] = cur
                    push(heap, (nd, v))

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, stem + ".out")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(answers))
        fh.write("\n")


if __name__ == "__main__":
    main()

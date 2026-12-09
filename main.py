"""Shortest Path Blitz solver.

Reads one case from /input/<id>.in, writes answers to /output/<id>.out.
One Dijkstra run per distinct query source, stopping as soon as every
target of that source is settled. Two search engines: a binary heap for
general weights (heap entries are one integer, distance in the high bits,
node in the low 15), and Dial's circular-bucket search when every weight
is 0, 1 or 2 (bucket width 3, distances processed in nondecreasing
order). Standard library only, exact integer arithmetic throughout.
"""

import heapq
import itertools
import os

INF = 1 << 62
SHIFT = 15
MASK = (1 << SHIFT) - 1


def _run_heap(s, tgt, adj, dist, touched, flag, ans):
    heappush = heapq.heappush
    heappop = heapq.heappop
    dist[s] = 0
    touched.append(s)
    heap = [s]
    remaining = len(tgt)
    while heap:
        key = heappop(heap)
        d = key >> SHIFT
        u = key & MASK
        if d != dist[u]:
            continue
        if flag[u]:
            flag[u] = 0
            for qi in tgt[u]:
                ans[qi] = d
            remaining -= 1
            if remaining == 0:
                return
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                if dist[v] == INF:
                    touched.append(v)
                dist[v] = nd
                heappush(heap, (nd << SHIFT) | v)


def _run_dial(s, tgt, adj, dist, touched, flag, ans):
    # Weights are only 0, 1, 2: three circular buckets hold every queued
    # node, because a relaxed distance is at most cur + 2. Buckets are
    # plain stacks; nodes in one bucket share one distance.
    b0 = []
    b1 = []
    b2 = []
    buckets = (b0, b1, b2)
    dist[s] = 0
    touched.append(s)
    b0.append(s)
    cur = 0
    queued = 1
    remaining = len(tgt)
    while queued:
        bk = buckets[cur % 3]
        if not bk:
            cur += 1
            continue
        u = bk.pop()
        queued -= 1
        if dist[u] != cur:
            continue
        if flag[u]:
            flag[u] = 0
            for qi in tgt[u]:
                ans[qi] = cur
            remaining -= 1
            if remaining == 0:
                return
        for v, w in adj[u]:
            nd = cur + w
            if nd < dist[v]:
                if dist[v] == INF:
                    touched.append(v)
                dist[v] = nd
                buckets[nd % 3].append(v)
                queued += 1


def main():
    in_dir = os.environ.get("SP_IN", "/input")
    out_dir = os.environ.get("SP_OUT", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    it = map(int, data.split())
    n = next(it)
    m = next(it)
    q = next(it)
    adj = [[] for _ in range(n)]
    max_w = 0
    eit = itertools.islice(it, 3 * m)
    for u, v, w in zip(eit, eit, eit):
        adj[u].append((v, w))
        if w > max_w:
            max_w = w
    # Group queries by source; within a source, by target.
    by_src = {}
    qit = itertools.islice(it, 2 * q)
    for qi, (s, t) in enumerate(zip(qit, qit)):
        d = by_src.get(s)
        if d is None:
            by_src[s] = {t: [qi]}
        else:
            lst = d.get(t)
            if lst is None:
                d[t] = [qi]
            else:
                lst.append(qi)
    ans = [-1] * q
    dist = [INF] * n
    flag = [0] * n
    run = _run_dial if max_w <= 2 else _run_heap
    for s, tgt in by_src.items():
        touched = []
        for t in tgt:
            flag[t] = 1
        run(s, tgt, adj, dist, touched, flag, ans)
        for u in touched:
            dist[u] = INF
        for t in tgt:
            flag[t] = 0
    out = "\n".join(map(str, ans)) + "\n"
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write(out)


main()

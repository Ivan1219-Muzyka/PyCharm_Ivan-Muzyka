from collections import deque
from heapq import heappush, heappop

graph = [[1, 2], [3, 4], [5], [], [5], []]

def bfs(g, s):
    q, seen = deque([s]), {s}
    while q:
        v = q.popleft()
        print("BFS відвідано:", v)
        for n in g[v]:
            if n not in seen:
                seen.add(n)
                q.append(n)

def dfs(g, v, seen=None):
    seen = seen or set()
    seen.add(v)
    print("DFS відвідано:", v)
    for n in g[v]:
        if n not in seen:
            dfs(g, n, seen)

def dijkstra(g, start, end):
    d, prev, q = {start: 0}, {}, [(0, start)]
    while q:
        cost, v = heappop(q)
        if v == end:
            break
        if cost != d[v]:
            continue
        for n, w in g[v]:
            new = cost + w
            if new < d.get(n, float("inf")):
                d[n], prev[n] = new, v
                heappush(q, (new, n))
    path, v = [], end
    while v in d:
        path.append(v)
        if v == start:
            break
        v = prev[v]
    print("Шлях:", " -> ".join(map(str, path[::-1])), "| Відстань:", d.get(end, "немає"))

bfs(graph, 0)
dfs(graph, 0)

weighted = [[(1, 4), (2, 2)], [(3, 5)], [(1, 1), (3, 8)], []]
dijkstra(weighted, 0, 3)

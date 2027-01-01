import sys
from collections import deque

input = sys.stdin.readline

n, m, k = map(int, input().split())
grid = [input().strip() for _ in range(n)]

total = n * m
adj = [[] for _ in range(total)]
start = -1
finish = -1

for r in range(n):
    row = grid[r]
    base = r * m
    for c in range(m):
        ch = row[c]
        if ch == '#':
            continue
        u = base + c
        if ch == 'S':
            start = u
        elif ch == 'F':
            finish = u
        if r > 0 and grid[r - 1][c] != '#':
            adj[u].append(u - m)
        if r + 1 < n and grid[r + 1][c] != '#':
            adj[u].append(u + m)
        if c > 0 and row[c - 1] != '#':
            adj[u].append(u - 1)
        if c + 1 < m and row[c + 1] != '#':
            adj[u].append(u + 1)

target_groups = []
for _ in range(k):
    r, c = map(int, input().split())
    r -= 1
    c -= 1
    tset = set()
    if r > 0 and grid[r - 1][c] != '#':
        tset.add((r - 1) * m + c)
    if r + 1 < n and grid[r + 1][c] != '#':
        tset.add((r + 1) * m + c)
    if c > 0 and grid[r][c - 1] != '#':
        tset.add(r * m + (c - 1))
    if c + 1 < m and grid[r][c + 1] != '#':
        tset.add(r * m + (c + 1))
    target_groups.append(tset)

target_groups.append({finish})

INF = 10**9
starts = [(0, start)]

for target_set in target_groups:
    if not target_set:
        print(-1)
        sys.exit(0)

    dist = [INF] * total
    done = [False] * total
    q = deque()
    starts.sort()
    idx = 0
    slen = len(starts)
    rem = len(target_set)

    # 정렬된 초기 상태(starts)와 BFS 큐(q)에서 더 작은 거리부터 꺼내어 O(nm)에 다익스트라 수행
    while q or idx < slen:
        if idx < slen and (not q or starts[idx][0] <= q[0][0]):
            d, u = starts[idx]
            idx += 1
            if done[u]:
                continue
            dist[u] = d
        else:
            d, u = q.popleft()
            if done[u]:
                continue

        done[u] = True
        if u in target_set:
            rem -= 1
            if rem == 0:
                break

        nd = d + 1
        for v in adj[u]:
            if nd < dist[v]:
                dist[v] = nd
                q.append((nd, v))

    next_starts = [(dist[v], v) for v in target_set if dist[v] < INF]
    if not next_starts:
        print(-1)
        sys.exit(0)

    starts = next_starts

print(starts[0][0])
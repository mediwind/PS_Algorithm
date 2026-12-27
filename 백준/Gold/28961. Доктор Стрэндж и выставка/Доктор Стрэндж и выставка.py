import sys
from collections import deque

input = sys.stdin.readline

MAX_B = 19
FULL = (1 << MAX_B) - 1

n, k = map(int, input().split())
a = list(map(int, input().split()))

if 0 in a:
    print("YES")
    sys.exit(0)

if k == 1:
    print("NO")
    sys.exit(0)

unique_a = list(set(a))
INF = 10**9
dist = [INF] * (1 << MAX_B)
q = deque()

for x in unique_a:
    if dist[x] > 1:
        dist[x] = 1
        q.append(x)

while q:
    u = q.popleft()
    if u == 0:
        break
    du = dist[u]
    if du >= k:
        continue
    for x in unique_a:
        v = u & x
        if dist[v] > du + 1:
            dist[v] = du + 1
            q.append(v)
            if v == 0:
                break

print("YES" if dist[0] <= k else "NO")
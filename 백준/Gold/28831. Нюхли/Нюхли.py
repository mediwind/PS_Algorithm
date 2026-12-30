import sys
from collections import deque

input = sys.stdin.readline

n = int(input())
adj = [[] for _ in range(n + 1)]

for _ in range(n - 1):
    u, v = map(int, input().split())
    adj[u].append(v)
    adj[v].append(u)

dist = [-1] * (n + 1)
src = [0] * (n + 1)
q = deque()

# 차수가 1인 모든 리프 노드를 시작점으로 멀티소스 BFS 초기화
for i in range(1, n + 1):
    if len(adj[i]) == 1:
        dist[i] = 0
        src[i] = i
        q.append(i)

ans = n

while q:
    u = q.popleft()
    du = dist[u]
    su = src[u]
    for v in adj[u]:
        if dist[v] == -1:
            dist[v] = du + 1
            src[v] = su
            q.append(v)
        elif src[v] != su:
            cand = du + dist[v] + 1
            if cand < ans:
                ans = cand

print(ans)
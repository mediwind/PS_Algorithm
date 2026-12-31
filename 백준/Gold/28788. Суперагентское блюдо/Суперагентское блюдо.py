import sys
from collections import defaultdict, deque

input = sys.stdin.readline

n = int(input())
targets = input().split()

m = int(input())
shop = {}
nodes = set(targets)

for _ in range(m):
    name, price = input().split()
    price = int(price)
    nodes.add(name)
    if name not in shop or price < shop[name]:
        shop[name] = price

k = int(input())
recipe = {}
adj = defaultdict(list)
indeg = defaultdict(int)

for _ in range(k):
    parts = input().split()
    made = parts[1]
    reqs = parts[2:]
    nodes.add(made)
    recipe[made] = reqs
    indeg[made] = len(reqs)
    for r in reqs:
        nodes.add(r)
        adj[r].append(made)

# 확보 불가능 상태를 None으로 두고 상점 가격으로 초기화
dp = {x: shop.get(x, None) for x in nodes}
q = deque(x for x in nodes if indeg[x] == 0)

while q:
    u = q.popleft()
    if u in recipe:
        total = 0
        possible = True
        for r in recipe[u]:
            if dp[r] is None:
                possible = False
                break
            total += dp[r]
        if possible and (dp[u] is None or total < dp[u]):
            dp[u] = total

    for nxt in adj[u]:
        indeg[nxt] -= 1
        if indeg[nxt] == 0:
            q.append(nxt)

ans = 0
for t in targets:
    if dp[t] is None:
        print(-1)
        sys.exit(0)
    ans += dp[t]

print(ans)
import sys
input = sys.stdin.readline

N, T = map(int, input().split())

adj = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    adj[u].append(v)
    adj[v].append(u)

cats = list(map(int, input().split()))

# dp[u]: 현재 시각에 u번 장소에 있을 때 뽀미를 만난 최대 횟수
dp = [0] * (N + 1)

# 시각 1 초기 상태: 시작 위치는 자유이므로 C_1에서 시작하면 1회 만남
dp[cats[0]] = 1

# 시각 2부터 T까지 순차적으로 상태 전이
for t in range(1, T):
    # 1. 현재 위치에 그대로 머무르는 경우를 기본값으로 복사
    next_dp = dp[:]
    
    # 2. 인접한 장소로 이동하는 경우 최댓값 갱신
    for u in range(1, N + 1):
        val = dp[u]
        for v in adj[u]:
            if val > next_dp[v]:
                next_dp[v] = val
                
    # 3. 시각 t에 뽀미가 나타난 장소에 있다면 만남 횟수 +1
    next_dp[cats[t]] += 1
    dp = next_dp

print(max(dp[1:]))
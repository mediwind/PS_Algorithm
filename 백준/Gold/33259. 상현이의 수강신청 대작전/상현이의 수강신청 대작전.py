import sys
input = sys.stdin.readline

N, M = map(int, input().split())

courses = [(0, 0)]
for _ in range(N):
    p, c = map(int, input().split())
    courses.append((p, c))

# dp[i][w]: 1~i번 과목까지 고려했을 때, 학점 w 이하로 얻을 수 있는 최대 선호도 합
dp = [[0] * (M + 1) for _ in range(N + 1)]

for i in range(1, N + 1):
    p, c = courses[i]
    prev = dp[i - 1]
    curr = prev[:]
    for w in range(c, M + 1):
        val = prev[w - c] + p
        if val > curr[w]:
            curr[w] = val
    dp[i] = curr

# 최대 선호도와 해당 학점 위치 탐색
max_pref = 0
best_w = 0
for w in range(1, M + 1):
    if dp[N][w] > max_pref:
        max_pref = dp[N][w]
        best_w = w

# 최소 한 과목도 신청할 수 없는 경우 (모든 과목의 학점이 M 초과)
if max_pref == 0:
    print(-1)
else:
    selected = []
    w = best_w
    # N번 과목부터 1번 과목까지 역추적
    for i in range(N, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected.append(i)
            w -= courses[i][1]

    selected.reverse()
    print(len(selected))
    print(*selected)
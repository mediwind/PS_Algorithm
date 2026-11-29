import sys
input = sys.stdin.readline

MOD = 100000
w, h = map(int, input().split())

# dp[x][y][dir][turned]
# dir: 0(동쪽), 1(북쪽) / turned: 0(직진으로 도착), 1(꺾어서 도착)
dp = [[[[0] * 2 for _ in range(2)] for _ in range(h + 1)] for _ in range(w + 1)]

# 초기값: (1, 1)에서 출발할 때는 방향 전환으로 치지 않음
for x in range(2, w + 1):
    dp[x][1][0][0] = 1
for y in range(2, h + 1):
    dp[1][y][1][0] = 1

for x in range(2, w + 1):
    for y in range(2, h + 1):
        # 1. 동쪽(0)으로 (x, y)에 도착하는 경우
        dp[x][y][0][0] = (dp[x - 1][y][0][0] + dp[x - 1][y][0][1]) % MOD
        dp[x][y][0][1] = dp[x - 1][y][1][0] % MOD
        
        # 2. 북쪽(1)으로 (x, y)에 도착하는 경우
        dp[x][y][1][0] = (dp[x][y - 1][1][0] + dp[x][y - 1][1][1]) % MOD
        dp[x][y][1][1] = dp[x][y - 1][0][0] % MOD

ans = (
    dp[w][h][0][0]
    + dp[w][h][0][1]
    + dp[w][h][1][0]
    + dp[w][h][1][1]
) % MOD

print(ans)
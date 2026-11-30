import sys
input = sys.stdin.readline

N = int(input())

# dp[n]: 좌우 대칭을 고려하지 않고 2 x n 보드를 채우는 전체 경우의 수
dp = [0] * (N + 1)
dp[0] = 1
dp[1] = 1

for i in range(2, N + 1):
    dp[i] = dp[i - 1] + 2 * dp[i - 2]

# 좌우 대칭인 경우의 수(sym) 계산
if N % 2 == 1:
    sym = dp[(N - 1) // 2]
else:
    sym = dp[N // 2] + 2 * dp[(N - 2) // 2]

# 전체 경우의 수에 대칭 경우의 수를 한 번 더 더해 2로 나눔
ans = (dp[N] + sym) // 2
print(ans)
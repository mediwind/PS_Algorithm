import sys
input = sys.stdin.readline

n = int(input())

# dp[i]: 3 x 2i 크기의 바닥을 도미노로 채우는 경우의 수
dp = [0] * (n + 1)
dp[0] = 1
dp[1] = 3

# dp[0]부터 dp[i - 2]까지의 누적합을 저장하는 변수
prev_sum = 0

for i in range(2, n + 1):
    prev_sum += dp[i - 2]
    dp[i] = 3 * dp[i - 1] + 2 * prev_sum

print(dp[n])
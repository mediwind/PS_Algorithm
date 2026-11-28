import sys
input = sys.stdin.readline

MOD = 998244353

t = int(input())
arr = list(map(int, input().split()))

max_n = max(arr)
max_stack = max_n // 2 + 2

# dp[i][j]: P를 i개 사용했을 때 스택에 j개가 남아 있는 경우의 수
dp = [[0] * max_stack for _ in range(max_n + 1)]
dp[0][0] = 1

for i in range(1, max_n + 1):
    row = dp[i]
    prev1 = dp[i - 1]
    
    # j = 0일 때는 직전 상태에서 P(pop) 연산을 한 경우만 존재
    row[0] = prev1[1]
    
    # i >= 2일 때 j = 1부터 최대 스택 높이(i // 2)까지 계산
    if i >= 2:
        prev2 = dp[i - 2]
        for j in range(1, i // 2 + 1):
            row[j] = (prev2[j - 1] + prev1[j + 1]) % MOD

for n in arr:
    ans = sum(dp[n]) % MOD
    if ans == 0:
        print(-1)
    else:
        print(ans)
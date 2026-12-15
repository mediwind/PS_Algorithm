import sys
input = sys.stdin.readline

MOD = 10**9 + 9
n, k = map(int, input().split())

def count_at_most(length, max_depth):
    if max_depth < 0:
        return 0
    
    # dp[b]: 현재 길이에서 괄호 차이('(' - ')')가 b인 경우의 수
    dp = [0] * (max_depth + 1)
    dp[0] = 1
    
    for _ in range(length):
        next_dp = [0] * (max_depth + 1)
        for b in range(max_depth + 1):
            val = dp[b]
            if val == 0:
                continue
            # 1. '0'을 붙이는 경우
            next_dp[b] = (next_dp[b] + val) % MOD
            # 2. '('를 붙이는 경우
            if b + 1 <= max_depth:
                next_dp[b + 1] = (next_dp[b + 1] + val) % MOD
            # 3. ')'를 붙이는 경우
            if b - 1 >= 0:
                next_dp[b - 1] = (next_dp[b - 1] + val) % MOD
        dp = next_dp
        
    return dp[0]

ans = (count_at_most(n, k) - count_at_most(n, k - 1)) % MOD
print(ans)
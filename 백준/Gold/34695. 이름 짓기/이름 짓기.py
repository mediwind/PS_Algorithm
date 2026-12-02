import sys
input = sys.stdin.readline

MOD = 10**9 + 7
K, N = map(int, input().split())

# prev_chars[v]: v 문자 바로 앞에 올 수 있는 문자 u들의 목록 (uv가 허용된 조합)
prev_chars = [[] for _ in range(26)]

# dp[c]: 현재 길이에서 마지막 문자가 c인 유효한 이름의 개수
dp = [0] * 26

for _ in range(K):
    s = input().strip()
    u = ord(s[0]) - ord('a')
    v = ord(s[1]) - ord('a')
    
    prev_chars[v].append(u)
    # 길이 2인 초기 상태 반영
    dp[v] += 1

# 길이 2인 이름들의 개수 합산
ans = sum(dp) % MOD

# 길이 3부터 N까지 순차적으로 계산
for _ in range(3, N + 1):
    dp = [sum(dp[u] for u in prev_chars[v]) % MOD for v in range(26)]
    ans = (ans + sum(dp)) % MOD

print(ans)
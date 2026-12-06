import sys
input = sys.stdin.readline

MOD = 1000000007

t = int(input())
queries = [int(input()) for _ in range(t)]
max_n = max(queries)

# e[i]: i번째 칸이 빈 칸(□)인 경우의 수
# s[i]: i번째 칸의 돌 그룹이 왼쪽에 빈 칸을 이미 확보한(안전한) 경우의 수
# u[i]: i번째 칸의 돌 그룹이 아직 왼쪽에 빈 칸이 없는(위험한) 경우의 수
e = [0] * (max_n + 1)
s = [0] * (max_n + 1)
u = [0] * (max_n + 1)

# 길이 1 초기 상태: [□] 1가지, [●]와 [○]는 왼쪽이 벽이므로 위험한 돌 2가지
e[1] = 1
s[1] = 0
u[1] = 2

for i in range(2, max_n + 1):
    e[i] = (e[i - 1] + s[i - 1] + u[i - 1]) % MOD
    s[i] = (2 * e[i - 1] + s[i - 1]) % MOD
    u[i] = (s[i - 1] + u[i - 1]) % MOD

for n in queries:
    print((e[n] + s[n]) % MOD)
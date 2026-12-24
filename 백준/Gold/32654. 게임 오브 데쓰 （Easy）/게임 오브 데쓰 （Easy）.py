import sys
input = sys.stdin.readline

n = int(input())
targets = [None] * (n + 1)
for i in range(1, n + 1):
    l, r = map(int, input().split())
    targets[i] = (l, r)

# dp[u]: 현재 step번 차례를 넘겼을 때 u번 참가자가 차례를 가질 수 있는지 여부
dp = [False] * (n + 1)
dp[1] = True  # step = 0: 1번 참가자(형진이)에서 시작

ans = -1
for step in range(1, 100):
    next_dp = [False] * (n + 1)
    for u in range(1, n + 1):
        if dp[u]:
            l, r = targets[u]
            next_dp[l] = True
            next_dp[r] = True
    dp = next_dp

    # 10 <= K <= 99 중 1번 참가자에게 도달 불가능한 K를 발견하면 즉시 정답 확정
    if step >= 10 and not dp[1]:
        ans = step
        break

print(ans)
import sys
input = sys.stdin.readline

INF = 10**9
a, b = map(int, input().split())

# dp0[x]: chance!를 사용하지 않고 a에서 x에 도달하는 최소 마법 횟수
# dp1[x]: chance!를 정확히 1번 사용하고 a에서 x에 도달하는 최소 마법 횟수
dp0 = [INF] * (b + 1)
dp1 = [INF] * (b + 1)

dp0[a] = 0

# 1. chance! 미사용 상태(dp0) 계산: +1, ×2만 허용
for x in range(a + 1, b + 1):
    best = dp0[x - 1]
    if x % 2 == 0 and dp0[x // 2] < best:
        best = dp0[x // 2]
    dp0[x] = best + 1

# 2. chance! 1회 사용 상태(dp1) 계산 (최소 10 * a 이상에서만 가능)
if b >= 10 * a:
    # 2-1. k에서 chance!(×10)를 사용해 10 * k로 바로 점프하는 경우 반영
    for k in range(a, b // 10 + 1):
        dp1[k * 10] = dp0[k] + 1

    # 2-2. 이미 chance!를 사용한 상태에서 +1, ×2로 이어 가는 경우 반영
    for x in range(10 * a + 1, b + 1):
        best = dp1[x - 1] + 1
        if x % 2 == 0:
            cand = dp1[x // 2] + 1
            if cand < best:
                best = cand
        if best < dp1[x]:
            dp1[x] = best

print(min(dp0[b], dp1[b]))
import sys
input = sys.stdin.readline

n, a, b = map(int, input().split())
f = list(map(int, input().split()))

w = b - a + 1
full = (1 << w) - 1

dp = [0] * n

# 첫 거래 전 잔고는 0이며, 첫 거래 직후부터 [a, b] 범위를 만족해야 함
cur = 0
if a <= f[0] <= b:
    cur |= 1 << (f[0] - a)
if a <= -f[0] <= b:
    cur |= 1 << (-f[0] - a)

if cur == 0:
    print("Impossible")
    sys.exit(0)

dp[0] = cur

# 비트마스크 DP: 가능한 모든 잔고 전이를 한 번에 계산
for i in range(1, n):
    x = f[i]
    cur = ((cur << x) & full) | (cur >> x)
    if cur == 0:
        print("Impossible")
        sys.exit(0)
    dp[i] = cur

# 역추적: 마지막 단계에서 켜진 비트 중 가장 낮은 비트 하나 선택
ans = ['0'] * n
p = (dp[n - 1] & -dp[n - 1]).bit_length() - 1

for i in range(n - 1, 0, -1):
    x = f[i]
    if p >= x and ((dp[i - 1] >> (p - x)) & 1):
        ans[i] = '1'
        p -= x
    else:
        ans[i] = '0'
        p += x

# 첫 번째 거래 복원 (초기 잔고 0에서 +f[0] 또는 -f[0])
ans[0] = '1' if p + a == f[0] else '0'

print("".join(ans))
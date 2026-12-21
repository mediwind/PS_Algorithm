import sys
input = sys.stdin.readline

n, t = map(int, input().split())
lengths = list(map(int, input().split()))

fav = lengths[0]
others = lengths[1:]

# 좋아하는 곡이 [T, T + 1) 동안 재생되려면 시작 시각 S가 [low, high] 구간에 있어야 함
low = max(0, t - fav + 1)
high = t

# dp의 s번째 비트가 1이면 나머지 곡들의 일부 합으로 정확히 s초를 만들 수 있음을 의미
# (1차원 불리언 DP의 dp[s] = dp[s] or dp[s - x]와 동일한 상태 전이)
dp = 1  # 아무 곡도 고르지 않은 합 0초는 가능 (0번 비트 = 1)
mask = (1 << (high + 1)) - 1  # high초를 넘는 합은 무시

for x in others:
    if x <= high:
        dp = (dp | (dp << x)) & mask

# [low, high] 구간에 1인 비트(도달 가능한 시작 시각 S)가 하나라도 있는지 검사
range_mask = ((1 << (high - low + 1)) - 1) << low
print("Yes" if (dp & range_mask) else "No")
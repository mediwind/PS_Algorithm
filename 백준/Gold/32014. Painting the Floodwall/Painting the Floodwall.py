import sys
from bisect import bisect_right
input = sys.stdin.readline

N = int(input())
murals = [tuple(map(int, input().split())) for _ in range(N)]

# 끝나는 위치(b) 기준 오름차순 정렬
murals.sort(key=lambda x: x[1])

# 이분 탐색을 위해 끝나는 위치만 따로 추출
ends = [b for _, b in murals]

# dp[i]: 정렬된 1~i번째 작품까지 고려했을 때 칠할 수 있는 최대 길이
dp = [0] * (N + 1)

for i in range(1, N + 1):
    a, b = murals[i - 1]
    length = b - a
    
    # 끝나는 위치가 a 이하인 작품 중 가장 마지막 인덱스(1-based) 탐색
    j = bisect_right(ends, a)
    
    dp[i] = max(dp[i - 1], dp[j] + length)

print(dp[N])
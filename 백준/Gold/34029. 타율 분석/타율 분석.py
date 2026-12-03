import sys
import math
input = sys.stdin.readline

line = input().split()
A = float(line[0])
B = int(line[1])

total_prob = 0.0

for c in range(B + 1):
    # B타석 중 정확히 c번 안타를 칠 확률
    prob = math.comb(B, c) * (A ** c) * ((1 - A) ** (B - c))
    total_prob += prob
    
    # 누적 확률이 처음으로 0.05 이상이 되는 순간의 c 출력
    if total_prob >= 0.05:
        print(c)
        break
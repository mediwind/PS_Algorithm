import sys
from array import array
input = sys.stdin.readline

n, m = map(int, input().split())
grid = [input().strip() for _ in range(n)]

# arm[r][c]: (r, c)에서 상·좌·우 방향 연속 '1' 길이(자기 자신 포함) 중 최솟값
arm = [array('H', [0] * m) for _ in range(n)]
up = [0] * m

# 1. 위 -> 아래: up, left, right 세 방향 길이의 최솟값을 arm에 누적
for r in range(n):
    row = grid[r]
    arm_row = arm[r]

    left = 0
    for c in range(m):
        if row[c] == '1':
            u = up[c] + 1
            up[c] = u
            left += 1
            arm_row[c] = left if left < u else u
        else:
            up[c] = 0
            left = 0

    right = 0
    for c in range(m - 1, -1, -1):
        if row[c] == '1':
            right += 1
            if right < arm_row[c]:
                arm_row[c] = right
        else:
            right = 0

# 2. 아래 -> 위, 오른쪽 -> 왼쪽으로 순회하며 down 길이를 합치고 최우선 좌표 갱신
down = [0] * m
best_len = 0
best_r = -1
best_c = -1

for r in range(n - 1, -1, -1):
    row = grid[r]
    arm_row = arm[r]
    for c in range(m - 1, -1, -1):
        if row[c] == '1':
            d = down[c] + 1
            down[c] = d
            cur = arm_row[c]
            if d < cur:
                cur = d
            if cur >= best_len:
                best_len = cur
                best_r = r
                best_c = c
        else:
            down[c] = 0

if best_len == 0:
    print(-1)
else:
    print(4 * best_len - 3)
    print(best_r + 1, best_c + 1)
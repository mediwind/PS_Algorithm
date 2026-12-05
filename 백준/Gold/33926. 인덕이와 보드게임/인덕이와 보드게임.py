import sys
input = sys.stdin.readline

INF = 10**18
N, M = map(int, input().split())

board = [list(map(int, input().split())) for _ in range(N)]
colors = [list(map(int, input().split())) for _ in range(N)]

max_dp = [[-INF] * M for _ in range(N)]
min_dp = [[INF] * M for _ in range(N)]

# 시작점 (1행 1열은 항상 흰색)
max_dp[0][0] = board[0][0]
min_dp[0][0] = board[0][0]

for r in range(N):
    for c in range(M):
        if r == 0 and c == 0:
            continue

        prev_max = -INF
        prev_min = INF

        # 1. 위쪽 칸에서 내려오는 경우
        if r > 0:
            if max_dp[r - 1][c] > prev_max:
                prev_max = max_dp[r - 1][c]
            if min_dp[r - 1][c] < prev_min:
                prev_min = min_dp[r - 1][c]

        # 2. 왼쪽 칸에서 오른쪽으로 오는 경우
        if c > 0:
            if max_dp[r][c - 1] > prev_max:
                prev_max = max_dp[r][c - 1]
            if min_dp[r][c - 1] < prev_min:
                prev_min = min_dp[r][c - 1]

        # 현재 칸의 숫자를 먼저 더함
        cand_max = prev_max + board[r][c]
        cand_min = prev_min + board[r][c]

        # 검은색 칸(1)이면 부호가 반전되면서 최댓값과 최솟값이 뒤바뀜
        if colors[r][c] == 1:
            max_dp[r][c] = -cand_min
            min_dp[r][c] = -cand_max
        else:
            max_dp[r][c] = cand_max
            min_dp[r][c] = cand_min

print(max_dp[N - 1][M - 1])
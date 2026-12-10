import sys
input = sys.stdin.readline

n, m = map(int, input().split())
grid = [input().strip() for _ in range(n)]

# parent[r][c]: (r, c)에 도달하기 위해 직전 행에서 이동한 방향 ('L', 'F', 'R'), 시작점은 'S'
parent = [[None] * m for _ in range(n)]

# 1. 첫 번째 행의 빈 칸('_')들을 시작 가능 지점으로 초기화
for c in range(m):
    if grid[0][c] == '_':
        parent[0][c] = 'S'

# 2. 두 번째 행부터 마지막 행까지 도달 가능 여부 및 이동 방향 기록
for r in range(1, n):
    row_str = grid[r]
    prev_parent = parent[r - 1]
    curr_parent = parent[r]
    
    for c in range(m):
        if row_str[c] == '*':
            continue
            
        # 왼쪽 위(c - 1)에서 오른쪽 아래('R')로 이동해 오는 경우
        if c > 0 and prev_parent[c - 1] is not None:
            curr_parent[c] = 'R'
        # 바로 위(c)에서 아래('F')로 이동해 오는 경우
        elif prev_parent[c] is not None:
            curr_parent[c] = 'F'
        # 오른쪽 위(c + 1)에서 왼쪽 아래('L')로 이동해 오는 경우
        elif c + 1 < m and prev_parent[c + 1] is not None:
            curr_parent[c] = 'L'

# 3. 마지막 행에서 도달 가능한 칸 탐색
end_col = -1
for c in range(m):
    if parent[n - 1][c] is not None:
        end_col = c
        break

if end_col == -1:
    print("impossible")
else:
    path = []
    curr_c = end_col
    
    # 마지막 행부터 첫 번째 행 직전까지 역추적
    for r in range(n - 1, 0, -1):
        move = parent[r][curr_c]
        path.append(move)
        if move == 'R':
            curr_c -= 1
        elif move == 'L':
            curr_c += 1
            
    path.reverse()
    # 문제의 레인 번호는 1번부터 시작하므로 curr_c + 1 출력
    print(curr_c + 1)
    print("".join(path))
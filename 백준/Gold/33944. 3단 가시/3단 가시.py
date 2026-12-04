import sys
input = sys.stdin.readline

T = int(input())

for _ in range(T):
    N = int(input())
    X = int(input())
    spikes = list(map(int, input().split()))

    # 1. 기준점(출발점 0, 가시들, 도착점 N) 목록 생성
    points = [0] + spikes + [N]

    # 2. 인접 기준점 사이의 간격이 8을 초과하면 8로 압축
    comp_points = [0]
    for i in range(1, len(points)):
        diff = points[i] - points[i - 1]
        if diff > 8:
            comp_points.append(comp_points[-1] + 8)
        else:
            comp_points.append(comp_points[-1] + diff)

    M = comp_points[-1]
    is_spike = [False] * (M + 4)

    # 압축된 좌표에 가시 위치 표시 (출발점 0과 도착점 M 제외)
    for idx in range(1, len(comp_points) - 1):
        is_spike[comp_points[idx]] = True

    # 3. 1차원 DP: dp[i] = 위치 i에 땅을 딛고 도달 가능 여부
    dp = [False] * (M + 4)
    dp[0] = True

    for i in range(M):
        if not dp[i]:
            continue
        # 한 칸 걷기 (+1)
        if not is_spike[i + 1]:
            dp[i + 1] = True
        # 점프하기 (+4)
        if not is_spike[i + 4]:
            dp[i + 4] = True

    # 도착점 M에 도달했거나 공중에서 M을 지나친 경우 클리어
    if dp[M] or dp[M + 1] or dp[M + 2] or dp[M + 3]:
        print("POSSIBLE")
    else:
        print("IMPOSSIBLE")
import sys
input = sys.stdin.readline

t = int(input())

for _ in range(t):
    s, l_str, r_str, k_str = input().split()
    l = int(l_str)
    r = int(r_str)
    k = int(k_str)
    n = len(s)

    # 자릿수보다 더 많은 조각으로 나눌 수는 없음
    if k > n:
        print(0)
        continue

    # 1. vals[i][j]: 부분 문자열 s[i:j]의 정수값 (리딩 제로로 유효하지 않으면 -1)
    vals = [[-1] * (n + 1) for _ in range(n)]
    for i in range(n):
        if s[i] == '0':
            # '0' 혼자 길이 1인 경우만 허용
            vals[i][i + 1] = 0
        else:
            num = 0
            for j in range(i + 1, n + 1):
                num = num * 10 + (ord(s[j - 1]) - 48)
                vals[i][j] = num

    # 2. dp[i][j]: 현재 cnt개 조각으로 나누었고 마지막 조각이 s[i:j]인 경우의 수
    dp = [[0] * (n + 1) for _ in range(n)]
    for j in range(1, n + 1):
        if vals[0][j] != -1:
            dp[0][j] = 1

    # 3. cnt = 1 .. k - 1 단계에 걸쳐 다음 조각 s[j:nxt]를 이어 붙임
    for cnt in range(1, k):
        next_dp = [[0] * (n + 1) for _ in range(n)]
        max_j = n - (k - cnt)
        max_nxt = n - (k - cnt - 1)

        for i in range(cnt - 1, max_j):
            row = dp[i]
            val_row = vals[i]
            for j in range(i + 1, max_j + 1):
                cur = row[j]
                if cur == 0:
                    continue

                prev_val = val_row[j]
                nxt_vals = vals[j]
                for nxt in range(j + 1, max_nxt + 1):
                    nxt_val = nxt_vals[nxt]
                    # s[j] == '0'이라 길이가 2 이상인 조각이 불가능해지면 이후도 모두 불가능
                    if nxt_val == -1:
                        break
                    diff = prev_val - nxt_val
                    if diff < 0:
                        diff = -diff
                    if l <= diff <= r:
                        next_dp[j][nxt] += cur

        dp = next_dp

    # 4. 정확히 k번째 조각이 문자열 끝(n)에서 끝나는 모든 경우의 수 합산
    ans = 0
    for i in range(k - 1, n):
        ans += dp[i][n]

    print(ans)
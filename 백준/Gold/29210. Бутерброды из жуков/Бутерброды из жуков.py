import sys
input = sys.stdin.readline

n, k = map(int, input().split())
a = [0] + list(map(int, input().split()))

# 각 샌드위치는 벌레 s마리당 빵이 s조각 또는 s+1조각 필요하므로 n <= k <= 2n 이어야 함
if k < n or k > 2 * n:
    print("Impossible")
else:
    t = k - n  # 빵으로 끝나는 샌드위치 수 = 필요한 최소 샌드위치 개수

    # 1. dp_free[x]: 샌드위치 개수 제한 없이(0개 이상) 벌레 x마리를 담을 때의 최대 만족도
    dp_free = [0] * (n + 1)
    for x in range(1, n + 1):
        best = 0
        for s in range(1, x + 1):
            cand = dp_free[x - s] + a[s]
            if cand > best:
                best = cand
        dp_free[x] = best

    if t == 0:
        print(dp_free[n])
    elif t == n:
        print(n * a[1])
    else:
        # 2. exact_t[x]: 정확히 t개의 샌드위치로 벌레 x마리를 담을 때의 최대 만족도
        #    (max-plus 합성곱을 이진 거듭제곱으로 O(n^2 log t)에 계산)
        res = []
        lo_res = 0
        base = a[:]  # 정확히 1개의 샌드위치로 벌레 s마리를 담을 때의 만족도
        lo_base = 1
        exp = t

        while exp > 0:
            if exp & 1:
                if lo_res == 0:
                    res = base[:]
                    lo_res = lo_base
                else:
                    nxt = [-1] * (n + 1)
                    for i in range(lo_res, n - lo_base + 1):
                        ri = res[i]
                        for j in range(lo_base, n - i + 1):
                            cand = ri + base[j]
                            idx = i + j
                            if cand > nxt[idx]:
                                nxt[idx] = cand
                    res = nxt
                    lo_res += lo_base

            exp >>= 1
            if exp > 0:
                nxt = [-1] * (n + 1)
                for i in range(lo_base, n - lo_base + 1):
                    bi = base[i]
                    for j in range(lo_base, n - i + 1):
                        cand = bi + base[j]
                        idx = i + j
                        if cand > nxt[idx]:
                            nxt[idx] = cand
                base = nxt
                lo_base *= 2

        # 3. 필수 t개 묶음(x마리) + 나머지 묶음(n - x마리)의 최댓값 선택
        ans = 0
        for x in range(t, n + 1):
            cand = res[x] + dp_free[n - x]
            if cand > ans:
                ans = cand

        print(ans)
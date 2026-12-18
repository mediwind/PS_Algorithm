import sys
input = sys.stdin.readline

INF = 10**9
to_idx = {'R': 0, 'P': 1, 'S': 2}

t = int(input())

for case_num in range(1, t + 1):
    s = input().strip()
    n = len(s)
    orig = [to_idx[ch] for ch in s]

    ans = INF

    # 0번 사람의 최종 선택(first)을 R(0), P(1), S(2)로 고정하여 원형을 일직선으로 펼침
    for first in range(3):
        dp = [INF, INF, INF]
        dp[first] = 0 if orig[0] == first else 1

        for i in range(1, n):
            next_dp = [INF, INF, INF]
            for curr in range(3):
                cost = 0 if orig[i] == curr else 1
                best_prev = INF
                for prev in range(3):
                    if prev != curr and dp[prev] < best_prev:
                        best_prev = dp[prev]
                next_dp[curr] = best_prev + cost
            dp = next_dp

        # 마지막 사람(n - 1번)은 0번 사람의 최종 선택(first)과 달라야 함
        for last in range(3):
            if last != first and dp[last] < ans:
                ans = dp[last]

    print(f"Case #{case_num}: {ans}")
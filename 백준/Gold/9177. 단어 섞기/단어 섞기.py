import sys
input = sys.stdin.readline

T = int(input())

for tc in range(1, T + 1):
    A, B, C = input().split()
    len_a = len(A)
    len_b = len(B)

    # dp[i][j]: A에서 i개, B에서 j개를 뽑아 C의 (i + j)번째까지 만들 수 있으면 1
    dp = [[0] * (len_b + 1) for _ in range(len_a + 1)]
    dp[0][0] = 1

    for i in range(len_a + 1):
        for j in range(len_b + 1):
            # 1. 위쪽 칸(i - 1, j)에서 A의 i번째 글자를 사용해 내려오는 경우
            if i > 0 and dp[i - 1][j] == 1 and A[i - 1] == C[i + j - 1]:
                dp[i][j] = 1
            
            # 2. 왼쪽 칸(i, j - 1)에서 B의 j번째 글자를 사용해 오른쪽으로 오는 경우
            if j > 0 and dp[i][j - 1] == 1 and B[j - 1] == C[i + j - 1]:
                dp[i][j] = 1

    if dp[len_a][len_b] == 1:
        print(f"Data set {tc}: yes")
    else:
        print(f"Data set {tc}: no")
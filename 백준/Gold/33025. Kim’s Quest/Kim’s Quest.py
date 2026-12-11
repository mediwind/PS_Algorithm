import sys
input = sys.stdin.readline

MOD = 998244353
n = int(input())
arr = list(map(int, input().split()))

# dp1[p]: 길이가 1이고 원소의 홀짝이 p인 부분수열 개수
dp1 = [0, 0]
# dp2[p1][p2]: 길이가 2이고 홀짝이 (p1, p2)인 부분수열 개수
dp2 = [[0, 0], [0, 0]]
# dp3[p1][p2]: 길이가 3 이상이며 조건을 만족하고 끝 두 홀짝이 (p1, p2)인 개수
dp3 = [[0, 0], [0, 0]]

for num in arr:
    x = num % 2

    # 현재 원소를 선택하지 않고 건너뛰는 경우를 기본값으로 복사
    new_dp1 = dp1[:]
    new_dp2 = [row[:] for row in dp2]
    new_dp3 = [row[:] for row in dp3]

    # 1. 길이 3 이상인 수열 뒤에 x를 붙이는 경우
    for p1 in range(2):
        for p2 in range(2):
            if (p1 + p2 + x) % 2 == 0:
                new_dp3[p2][x] = (new_dp3[p2][x] + dp3[p1][p2]) % MOD

    # 2. 길이 2인 수열 뒤에 x를 붙여 길이 3을 완성하는 경우
    for p1 in range(2):
        for p2 in range(2):
            if (p1 + p2 + x) % 2 == 0:
                new_dp3[p2][x] = (new_dp3[p2][x] + dp2[p1][p2]) % MOD

    # 3. 길이 1인 수열 뒤에 x를 붙여 길이 2를 만드는 경우
    for p1 in range(2):
        new_dp2[p1][x] = (new_dp2[p1][x] + dp1[p1]) % MOD

    # 4. x 하나로 길이 1인 수열을 새로 시작하는 경우
    new_dp1[x] = (new_dp1[x] + 1) % MOD

    dp1 = new_dp1
    dp2 = new_dp2
    dp3 = new_dp3

ans = (dp3[0][0] + dp3[0][1] + dp3[1][0] + dp3[1][1]) % MOD
print(ans)
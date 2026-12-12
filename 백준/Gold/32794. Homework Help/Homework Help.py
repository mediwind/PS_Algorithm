import sys
from bisect import bisect_left
input = sys.stdin.readline

n = int(input())

# inv[i]: 1번부터 i번 인덱스까지의 역순쌍 개수
inv = [0] * (n + 1)

# 1. ? 1 i 형태의 쿼리를 n - 1번 수행
for i in range(2, n + 1):
    print(f"? 1 {i}", flush=True)
    res = int(input())
    if res == -1:
        sys.exit(0)
    inv[i] = res

# c[i]: p[1..i-1] 중 p[i]보다 큰 원소의 개수
c = [0] * (n + 1)
for i in range(2, n + 1):
    c[i] = inv[i] - inv[i - 1]

# 2. 뒤에서부터 남은 숫자 중 (i - 1 - c[i])번째 원소를 뽑아 순열 복원
rem = list(range(1, n + 1))
p = [0] * n

for i in range(n, 0, -1):
    idx = i - 1 - c[i]
    p[i - 1] = rem.pop(idx)

# 3. 복원된 순열 p에서 가장 긴 증가하는 부분 수열(LIS) 길이 계산
lis = []
for x in p:
    pos = bisect_left(lis, x)
    if pos == len(lis):
        lis.append(x)
    else:
        lis[pos] = x

print(f"! {len(lis)}", flush=True)
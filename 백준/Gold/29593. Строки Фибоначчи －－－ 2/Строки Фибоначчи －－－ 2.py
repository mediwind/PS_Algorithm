import sys
input = sys.stdin.readline

t = int(input())
queries = [tuple(map(int, input().split())) for _ in range(t)]

# max_n이 0으로 들어와도 length[1], cnt_a[1] 초기화 시 오류가 없도록 최소 1 보장
max_n = max(1, max(n for n, _ in queries))

# length[i]: 피보나치 문자열 F_i의 전체 길이
# cnt_a[i]: 피보나치 문자열 F_i 전체에 포함된 'a'의 개수
length = [0] * (max_n + 1)
cnt_a = [0] * (max_n + 1)

length[0] = 1
length[1] = 1
cnt_a[0] = 1
cnt_a[1] = 0

for i in range(2, max_n + 1):
    length[i] = length[i - 2] + length[i - 1]
    cnt_a[i] = cnt_a[i - 2] + cnt_a[i - 1]

for n, k in queries:
    ans = 0
    while k > 0:
        # 현재 문자열 전체를 포함하는 경우 바로 개수를 더하고 종료
        if k == length[n]:
            ans += cnt_a[n]
            break

        # F_n = F_{n-2} + F_{n-1} 순서이므로 앞쪽 길이는 length[n - 2]
        left_len = length[n - 2]
        if k <= left_len:
            n -= 2
        else:
            ans += cnt_a[n - 2]
            k -= left_len
            n -= 1

    print(ans)
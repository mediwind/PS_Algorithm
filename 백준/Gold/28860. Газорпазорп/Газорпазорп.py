import sys
input = sys.stdin.readline

a0, m, k = map(int, input().split())

step = m + 1

# 초기 상태 (a0, 1)이 필패(L)이면 즉시 포기
if k <= 1 or (k % 2 == 0 and (a0 - 1) % step == 0):
    print("I'm giving up", flush=True)
    sys.exit(0)

cur = a0
cnt = 1

while True:
    if k % 2 == 1:
        # k가 홀수: 항상 같은 수를 불러 cnt를 짝수로 유지
        cnt += 1
    else:
        # k가 짝수: (cur - 1) % (m + 1) == 0으로 내리거나, 같은 수를 불러 cnt를 홀수로 유지
        r = (cur - 1) % step
        if r != 0:
            cur -= r
            cnt = 1
        else:
            cnt += 1

    print(cur, flush=True)

    resp = input().strip()
    if not resp or resp == "I'm giving up":
        break

    nxt = int(resp)
    if nxt == cur:
        cnt += 1
    else:
        cur = nxt
        cnt = 1
import sys
input = sys.stdin.readline

n_str = str(int(input()))
k = int(input())
forbidden = set(map(int, input().split())) if k > 0 else set()

allowed = [d for d in range(10) if d not in forbidden]
allowed_nonzero = [d for d in allowed if d != 0]

m = len(allowed)
m_nz = len(allowed_nonzero)

# 첫 자리(1~9)에 쓸 수 있는 허용 숫자가 없으면 1 이상의 유효한 수가 존재하지 않음
if m_nz == 0:
    print(0)
else:
    allowed_set = set(allowed)
    L = len(n_str)

    # pow_m[r] = m^r 전처리
    pow_m = [1] * L
    for i in range(1, L):
        pow_m[i] = pow_m[i - 1] * m

    ans = 0

    # 1. 자릿수가 n보다 짧은 수 (1자리 ~ L - 1자리)
    for length in range(1, L):
        ans += m_nz * pow_m[length - 1]

    # 2. 자릿수가 n과 같은 L자리 수 중 n 이하인 수
    is_valid_n = True
    for i in range(L):
        cur = int(n_str[i])
        pool = allowed_nonzero if i == 0 else allowed
        smaller_cnt = sum(1 for d in pool if d < cur)

        ans += smaller_cnt * pow_m[L - 1 - i]

        if cur not in allowed_set:
            is_valid_n = False
            break

    # n 자체가 금지된 숫자를 하나도 포함하지 않는 경우 +1
    if is_valid_n:
        ans += 1

    print(ans)
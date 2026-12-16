import sys
input = sys.stdin.readline

N, M, K = map(int, input().split())

moves = [tuple(map(int, input().split())) for _ in range(K)]

L = int(input())
unsafe = [False] * N
for _ in range(L):
    x = int(input())
    unsafe[x] = True

# dp[c]: 현재 단계까지 마쳤을 때 차원 미아가 되지 않고 c번 차원에 도달할 수 있는지 여부
dp = [False] * N
dp[M] = True

for g, y in moves:
    next_dp = [False] * N
    for c in range(N):
        if not dp[c]:
            continue
        
        # 1. 맞았습니다를 받은 경우
        nxt_ac = (c + g) % N
        if not unsafe[nxt_ac]:
            next_dp[nxt_ac] = True
            
        # 2. 틀렸습니다를 받은 경우
        nxt_wa = (c + y) % N
        if not unsafe[nxt_wa]:
            next_dp[nxt_wa] = True
            
    dp = next_dp

print("utopia" if dp[0] else "dystopia")
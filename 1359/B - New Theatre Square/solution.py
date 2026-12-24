import sys
input = sys.stdin.readline
 
t = int(input())
for _ in range(t):
    n, m, x, y = map(int, input().split())
 
    pair_cost = min(y, 2 * x)
    total_cost = 0
 
    for _ in range(n):
        row = input().strip()
        for seg in row.split('*'):
            length = len(seg)
            total_cost += (length // 2) * pair_cost + (length % 2) * x
 
    print(total_cost)
import sys
input = sys.stdin.readline
 
t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    
    c = [0, 0, 0]
    for x in a:
        c[x % 3] += 1
        
    target = n // 3
    moves = 0
    
    for _ in range(2):
        for i in range(3):
            if c[i] > target:
                diff = c[i] - target
                c[i] -= diff
                c[(i + 1) % 3] += diff
                moves += diff
                
    print(moves)
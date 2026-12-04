import sys
input = sys.stdin.readline
 
t = int(input())
for _ in range(t):
    n = int(input())
    s = input().strip()
    
    twos = [i for i in range(n) if s[i] == '2']
    k = len(twos)
    
    if k == 1 or k == 2:
        print("NO")
        continue
        
    grid = [['='] * n for _ in range(n)]
    for i in range(n):
        grid[i][i] = 'X'
        
    for idx in range(k):
        winner = twos[idx]
        loser = twos[(idx + 1) % k]
        grid[winner][loser] = '+'
        grid[loser][winner] = '-'
        
    print("YES")
    for row in grid:
        print("".join(row))
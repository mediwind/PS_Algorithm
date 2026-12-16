import sys
input = sys.stdin.readline
 
t = int(input())
for _ in range(t):
    n = int(input())
    s = input().strip()
    
    open_cnt = 0
    moves = 0
    
    for ch in s:
        if ch == '(':
            open_cnt += 1
        else:
            if open_cnt > 0:
                open_cnt -= 1
            else:
                moves += 1
                
    print(moves)
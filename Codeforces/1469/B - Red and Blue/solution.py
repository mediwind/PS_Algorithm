import sys
input = sys.stdin.readline
 
t = int(input())
for _ in range(t):
    n = int(input())
    r = list(map(int, input().split()))
    m = int(input())
    b = list(map(int, input().split()))
    
    max_r = 0
    cur_r = 0
    for x in r:
        cur_r += x
        if cur_r > max_r:
            max_r = cur_r
            
    max_b = 0
    cur_b = 0
    for x in b:
        cur_b += x
        if cur_b > max_b:
            max_b = cur_b
            
    print(max_r + max_b)
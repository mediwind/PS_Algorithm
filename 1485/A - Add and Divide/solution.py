import sys
input = sys.stdin.readline
 
t = int(input())
for _ in range(t):
    a, b = map(int, input().split())
    
    ans = float('inf')
    
    for add in range(32):
        cur_b = b + add
        if cur_b == 1:
            continue
            
        cur_a = a
        ops = add
        while cur_a > 0:
            cur_a //= cur_b
            ops += 1
            
        if ops < ans:
            ans = ops
            
    print(ans)
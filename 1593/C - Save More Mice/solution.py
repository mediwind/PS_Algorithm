import sys
 
input = sys.stdin.readline
 
t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    mice = list(map(int, input().split()))
    
    mice.sort(reverse=True)
    
    cat_pos = 0
    saved = 0
    
    for x in mice:
        if cat_pos < x:
            cat_pos += n - x
            saved += 1
        else:
            break
            
    print(saved)
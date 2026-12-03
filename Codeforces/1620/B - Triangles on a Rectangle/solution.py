import sys
input = sys.stdin.readline
 
t = int(input())
for _ in range(t):
    w, h = map(int, input().split())
    max_double_area = 0
    
    for i in range(4):
        pts = list(map(int, input().split()))
        base = pts[-1] - pts[1]
        height = h if i < 2 else w
        
        if base * height > max_double_area:
            max_double_area = base * height
            
    print(max_double_area)
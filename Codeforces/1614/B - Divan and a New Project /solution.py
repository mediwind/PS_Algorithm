import sys
input = sys.stdin.readline
 
t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    
    buildings = []
    for i in range(n):
        buildings.append((a[i], i + 1))
    buildings.sort(reverse=True)
    
    coords = [0] * (n + 1)
    total_time = 0
    
    for idx, (visits, b_num) in enumerate(buildings):
        dist = idx // 2 + 1
        pos = dist if idx % 2 == 0 else -dist
        
        coords[b_num] = pos
        total_time += 2 * visits * dist
        
    print(total_time)
    print(*coords)
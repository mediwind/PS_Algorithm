import sys
input = sys.stdin.readline
 
t = int(input())
for _ in range(t):
    n = int(input())
    schedules = [list(map(int, input().split())) for _ in range(n)]
    
    half = n // 2
    possible = False
    
    for d1 in range(5):
        for d2 in range(d1 + 1, 5):
            cnt1 = 0
            cnt2 = 0
            valid_all = True
            
            for i in range(n):
                can1 = schedules[i][d1] == 1
                can2 = schedules[i][d2] == 1
                
                if not can1 and not can2:
                    valid_all = False
                    break
                if can1:
                    cnt1 += 1
                if can2:
                    cnt2 += 1
                    
            if valid_all and cnt1 >= half and cnt2 >= half:
                possible = True
                break
        if possible:
            break
            
    print("YES" if possible else "NO")
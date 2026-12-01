import sys
input = sys.stdin.readline
 
t = int(input())
for _ in range(t):
    n = int(input())
    s = input().strip()
    
    target = "".join(sorted(s))
    
    if s == target:
        print(0)
    else:
        diff_indices = []
        for i in range(n):
            if s[i] != target[i]:
                diff_indices.append(i + 1)
        
        print(1)
        print(len(diff_indices), *diff_indices)
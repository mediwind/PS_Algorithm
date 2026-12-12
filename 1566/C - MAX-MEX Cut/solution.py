import sys
input = sys.stdin.readline
 
t = int(input())
for _ in range(t):
    n = int(input())
    s1 = input().strip()
    s2 = input().strip()
 
    ans = 0
    i = 0
    while i < n:
        if s1[i] != s2[i]:
            ans += 2
            i += 1
        else:
            if i + 1 < n and s1[i + 1] == s2[i + 1] and s1[i] != s1[i + 1]:
                ans += 2
                i += 2
            else:
                if s1[i] == '0':
                    ans += 1
                i += 1
 
    print(ans)
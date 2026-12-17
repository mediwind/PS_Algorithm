import sys
input = sys.stdin.readline
 
n = int(input())
a = list(map(int, input().split()))
 
a.sort()
k = (n - 1) // 2
 
ans = []
for i in range(k):
    ans.append(a[k + i])
    ans.append(a[i])
 
ans.extend(a[2 * k:])
 
print(k)
print(*ans)
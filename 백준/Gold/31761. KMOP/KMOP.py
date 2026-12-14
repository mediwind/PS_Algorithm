import sys

def solve():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    
    n = int(data[0])
    words = data[1:]
    
    # 문제에서 정의한 모음 6개 (ASCII 코드 집합)
    vowels = {ord('A'), ord('E'), ord('I'), ord('O'), ord('U'), ord('Y')}
    INF = 10**9
    
    # dp[c]: 현재까지 만든 약어의 끝부분 연속 자음 개수가 c(0, 1, 2)일 때의 최소 길이
    dp0, dp1, dp2 = 0, INF, INF
    
    # 앞 3글자(bytes)별 전이 결과를 저장하는 캐시
    # 값 형태: ((c=0에서의 (end_c, L) 목록), (c=1에서의 목록), (c=2에서의 목록))
    cache = {}
    
    for i in range(n):
        prefix = words[i][:3]
        trans = cache.get(prefix)
        
        if trans is None:
            t0, t1, t2 = [], [], []
            for start_c, target in ((0, t0), (1, t1), (2, t2)):
                curr_c = start_c
                for length, ch in enumerate(prefix, 1):
                    if ch in vowels:
                        curr_c = 0
                    else:
                        curr_c += 1
                        if curr_c > 2:
                            break
                    target.append((curr_c, length))
            trans = (tuple(t0), tuple(t1), tuple(t2))
            cache[prefix] = trans
            
        nd0 = nd1 = nd2 = INF
        
        if dp0 < INF:
            for end_c, add_len in trans[0]:
                val = dp0 + add_len
                if end_c == 0:
                    if val < nd0: nd0 = val
                elif end_c == 1:
                    if val < nd1: nd1 = val
                else:
                    if val < nd2: nd2 = val
                    
        if dp1 < INF:
            for end_c, add_len in trans[1]:
                val = dp1 + add_len
                if end_c == 0:
                    if val < nd0: nd0 = val
                elif end_c == 1:
                    if val < nd1: nd1 = val
                else:
                    if val < nd2: nd2 = val
                    
        if dp2 < INF:
            for end_c, add_len in trans[2]:
                val = dp2 + add_len
                if end_c == 0:
                    if val < nd0: nd0 = val
                elif end_c == 1:
                    if val < nd1: nd1 = val
                else:
                    if val < nd2: nd2 = val
                    
        dp0, dp1, dp2 = nd0, nd1, nd2
        
        # 세 상태 모두 불가능해지면 조기 종료
        if dp0 == INF and dp1 == INF and dp2 == INF:
            print("*")
            return
            
    ans = min(dp0, dp1, dp2)
    print(ans if ans < INF else "*")

if __name__ == "__main__":
    solve()
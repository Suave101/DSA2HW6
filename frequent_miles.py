import sys
from heapq import heappush, heappop

def solve():
    data = sys.stdin.buffer.read().split()
    
    if not data:
        return
    n, m = int(data[0]), int(data[1])
    E = data[2:2 + 3 * m]
    adj = [[] for _ in range(n + 1)]
    for u, v, c in zip(map(int, E[0::3]), map(int, E[1::3]), map(int, E[2::3])):
        adj[u].append((v, c))

    INF = 1 << 62
    dist0 = [INF] * (n + 1)
    dist1 = [INF] * (n + 1)
    SH = (n + 1).bit_length() + 1
    MASK = (1 << SH) - 1
    dist0[1] = 0
    pq = [1 << 1]
    push, pop = heappush, heappop
    tgt = (n << 1) | 1

    while pq:
        key = pop(pq)
        d = key >> SH
        s = key & MASK
        if s == tgt:
            print(d)
            return
        u = s >> 1
        if s & 1:
            if d > dist1[u]:
                continue
            for v, c in adj[u]:
                nd = d + c
                if nd < dist1[v]:
                    dist1[v] = nd
                    push(pq, (nd << SH) | (v << 1) | 1)
        else:
            if d > dist0[u]:
                continue
            for v, c in adj[u]:
                nd = d + c
                if nd < dist0[v]:
                    dist0[v] = nd
                    push(pq, (nd << SH) | (v << 1))
                nd = d + (c >> 1)
                if nd < dist1[v]:
                    dist1[v] = nd
                    push(pq, (nd << SH) | (v << 1) | 1)
    print(min(dist0[n], dist1[n]))

if __name__ == "__main__":
    solve()

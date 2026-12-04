import sys
from collections import deque

def printResults(results):
    sol, bp = results
    cur = sol
    S = deque()
    S.append(sol)
    print("Yay! Found a solution.")
    while True:
        nxt = bp[cur]
        if nxt[2] != 6:
            S.append(nxt)
            cur = nxt
        else:
            break
    while S:
        cur = S.pop()
        print(getCase[cur[2]] + f" [a = {cur[0]}, b = {cur[1]}]")

def Full_DFS(numTownsP1: int, towns: list):
    S = deque()
    backpointers = {}
    visitedFoundFinished = [[False, -1, -1] for _ in range(numTownsP1)]
    iters = [iter(adj) for adj in towns]
    time = 0

    for i in range(1, numTownsP1):
        if not visitedFoundFinished[i][0]:
            visitedFoundFinished[i][0] = True
            time += 1
            visitedFoundFinished[i][1] = time
            S.append(i)

            while S:
                cur = S[-1]
                for neighbor in iters[cur]:
                    if not visitedFoundFinished[neighbor][0]:
                        visitedFoundFinished[neighbor][0] = True
                        time += 1
                        visitedFoundFinished[neighbor][1] = time
                        backpointers[neighbor] = cur
                        S.append(neighbor)
                        break
                else:
                    S.pop()
                    time += 1
                    visitedFoundFinished[cur][2] = time

    return backpointers, visitedFoundFinished

if __name__ == "__main__":
    it = iter(map(int, sys.stdin.read().split()))
    
    num_townsP1, roads = next(it) + 1, next(it)

    towns = [[] for _ in range(num_townsP1)]

    for _ in range(roads):
        towns[next(it)].append(next(it))

    results = Full_DFS(num_townsP1, towns)

    printResults(results=results)

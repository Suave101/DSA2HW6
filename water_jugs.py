import sys
from collections import deque

getCase = [
    "Fill Jug 1",
    "Fill Jug 2",
    "Empty Jug 1",
    "Empty Jug 2",
    "Pour Jug 1 -> Jug 2",
    "Pour Jug 2 -> Jug 1"
]

def printResults(results):
    if results is None:
        impossible()
    else:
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

def DFS(a: int, b: int, goal: int):
    S = deque()
    S.append((0, 0, 6))
    visited = []
    visited.append((0, 0))
    backpointers = {}
    while S:
        cur = S.pop()
        if isGoal(cur, goal):
            return cur, backpointers
        else:
            contenders = []
            # 3. pouring the contents of one jug into another (until the first becomes empty or the second reaches its capacity).
            newVolume = cur[0] + cur[1]
            # Pour B into A
            if a > newVolume:
                # No volume left in B
                contenders.append((newVolume, 0, 5))
            else:
                # Volume left in B
                contenders.append((a, cur[1] - (a - cur[0]), 5))
            # Pour A into B
            if b > newVolume:
                # No volume left in A
                contenders.append((0, newVolume, 4))
            else:
                # Volume left in B
                contenders.append((cur[0] - (b - cur[1]), b, 4))

            # 2. emptying out one of the jugs
            contenders.append((cur[0], 0, 3))
            contenders.append((0, cur[1], 2))

            # 1. filling one of the jugs to its capacity
            contenders.append((cur[0], b, 1))
            contenders.append((a, cur[1], 0))

            for contender in contenders:
                state = (contender[0], contender[1])
                if state not in visited:
                    visited.append(state)
                    backpointers[contender] = cur
                    S.append(contender)
    return None


def isGoal(state: tuple, goal: int):
    return state[0] + state[1] == goal

def impossible():
    print("Impossible!")

if __name__ == "__main__":
    a, b, c = sys.stdin.read().split()

    results = DFS(int(a), int(b), int(c))

    printResults(results=results)

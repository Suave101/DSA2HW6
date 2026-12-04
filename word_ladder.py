import sys
from collections import deque

def printResults(results) -> None:
    if results is None:
        impossible()
    else:
        sol, bp = results
        cur = sol
        S = deque()
        S.append(sol)
        print("Yay! A word ladder is possible.")
        while True:
            nxt = bp[cur]
            if nxt is not None:
                S.append(nxt)
                cur = nxt
            else:
                break

        while S:
            cur = S.pop()
            print(cur)

def getValidOneAway(word: str, dictionary: set) -> list:
    validOneAway = []
    letters = "abcdefghijklmnopqrstuvwxyz"
    for i in range(0, 4):
        for letter in letters:
            if word[i] != letter:
                newWord = word[:i] + letter + word[i+1:]
                if newWord in dictionary:
                    validOneAway.append(newWord)
    return validOneAway

def BFS(start: str, valid_words: set, goal: str):
    Q = deque()
    Q.append(start)
    visited = {start}
    backpointers = {start: None}
    while Q:
        cur = Q.popleft()
        if isGoal(cur, goal):
            return cur, backpointers
        else:
            contenders = getValidOneAway(cur, valid_words)
            for contender in contenders:
                if contender not in visited:
                    visited.add(contender)
                    backpointers[contender] = cur
                    Q.append(contender)
    return None


def isGoal(state: str, goal: str):
    return state == goal

def impossible():
    print("Impossible!")

if __name__ == "__main__":
    # Take Input
    start, goal = sys.stdin.read().split()
    with open('dictionary4', 'r') as f:
        valid_words = set(f.read().split())

    # Run BFS
    results = BFS(start, valid_words, goal)

    # Print Results
    printResults(results=results)

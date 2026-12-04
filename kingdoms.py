import sys
from collections import deque

def full_dfs(num_towns_p1: int, towns: list):
    S = deque()
    visited = [False] * num_towns_p1
    iters = [iter(adj) for adj in towns]
    finish_order = []

    for i in range(1, num_towns_p1):
        if not visited[i]:
            visited[i] = True
            S.append(i)

            while S:
                cur = S[-1]
                for neighbor in iters[cur]:
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        S.append(neighbor)
                        break
                else:
                    S.pop()
                    finish_order.append(cur)

    return finish_order

def find_kingdoms(num_towns_p1: int, rev_towns: list, finish_order: list):
    S = deque()
    visited = [False] * num_towns_p1
    iters = [iter(adj) for adj in rev_towns]
    kingdom_id = [0] * num_towns_p1
    kingdom_count = 0

    for start_node in reversed(finish_order):
        if not visited[start_node]:
            kingdom_count += 1
            visited[start_node] = True
            kingdom_id[start_node] = kingdom_count
            S.append(start_node)

            while S:
                cur = S[-1]
                for neighbor in iters[cur]:
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        kingdom_id[neighbor] = kingdom_count
                        S.append(neighbor)
                        break
                else:
                    S.pop()

    return kingdom_count, kingdom_id

if __name__ == "__main__":
    data = sys.stdin.read().split()
    if data:
        it = iter(map(int, data))
        n = next(it)
        m = next(it)
        num_towns_p1 = n + 1

        towns = [[] for _ in range(num_towns_p1)]
        rev_towns = [[] for _ in range(num_towns_p1)]

        for _ in range(m):
            u, v = next(it), next(it)
            towns[u].append(v)
            rev_towns[v].append(u)

        finish_order = full_dfs(num_towns_p1, towns)
        k, labels = find_kingdoms(num_towns_p1, rev_towns, finish_order)

        print(k)
        print(" ".join(map(str, labels[1:])) + " ", end="")

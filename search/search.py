from collections import defaultdict, deque
import heapq

def bfs(path, start, target):
    q = deque()

    q.append((0, start, []))

    while q:
        total_dist, curr, prev = q.popleft()

        if curr == target:
            return total_dist, prev + [curr]

        for next, dist in path[curr].items():
            q.append((dist + total_dist, next, prev + [curr]))

# Don't store path, use pq for UCS
def ucs(path, start, target):
    q = []

    q.append((0, start, []))

    while q:
        total_dist, curr, prev = heapq.heappop(q)

        if curr == target:
            return total_dist, prev + [curr]

        for next, dist in path[curr].items():
            heapq.heappush(q, (dist + total_dist, next, prev + [curr]))


def ucs_path_reconstruction(path, start, target):
    q = []

    q.append((0, start))
    prev = defaultdict(str)
    total_dist = 0

    while q:
        total_dist, curr = heapq.heappop(q)

        if curr == target:
            break

        # FOr djkstras, can track distance and continue if the path is already too long

        for next, dist in path[curr].items():
            prev[next] = curr
            heapq.heappush(q, (dist + total_dist, next))

    path = []
    curr = target
    while curr != start:
        path.append(curr)
        curr = prev[curr]

    path.append(curr)
    path.reverse()

    return total_dist, path

if __name__ == "__main__":
    path = defaultdict(lambda: defaultdict(lambda: int))

    path['fedex']['usps'] = 1
    path['usps']['fedex'] = 2
    path['amazon']['fedex'] = 2
    path['amazon']['usps'] = 5


    for func in [bfs, ucs, ucs_path_reconstruction]:
        print(func.__name__)
        dist, path_res = func(path, 'amazon', 'usps')
        print(dist)
        print(path_res)
        print("")
from typing import Optional
import heapq
import random


# Basic nodes and comparators

class Node:

    def __init__(self, val: int, next: Optional['Node'] = None):
        self.val = val
        self.next = None

    def __str__(self):
        return f"Node val: {self.val}"

    def __dir__(self):
        return {"HAHA": 1}


class ComparatorClass:
    def __init__(self, val: int):
        self.val = val

    def __lt__(self, other):
        return self.val < other.val

    def __str__(self):
        return f"Val: {self.val}"


if __name__ == "__main__":
    # n = Node(1)
    # print(n)

    vals = [random.random() for _ in range(10)]
    vals = [ComparatorClass(val) for val in vals]

    # [print(val) for val in vals]

    heapq.heapify(vals)

    while vals:
        curr = heapq.heappop(vals)
        print(curr)

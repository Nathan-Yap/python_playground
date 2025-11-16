from dataclasses import dataclass
from collections import deque

@dataclass
class FunctionArgs:
    int1: int
    int2: int

def test(args: FunctionArgs):
    return args.int1 + args.int2

@dataclass
class BSTNode:
    val: int
    left: 'BSTNode' = None
    right: 'BSTNode' = None


for args, res in [
    (FunctionArgs(1, 2), 3),
    (FunctionArgs(4, 5), 9)
]:
    if test(args) == res:
        print("PASS")
    else:
        print("FAIL")

# BST
n0 = BSTNode(0)
n1 = BSTNode(1)
n2 = BSTNode(2)

n0.left = n1
n0.right = n2

def level_order_traversal(head):
    q = deque()

    q.append(head)

    while q:
        curr = q.popleft()
        print(curr.val)

        if curr.left:
            q.append(curr.left)
        if curr.right:
            q.append(curr.right)

level_order_traversal(n0)
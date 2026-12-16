"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        neighbors = {}

        def traverse(old):
            if old == None:
                return
            
            newNode = Node(old.val)

            neighbors[newNode.val] = newNode

            for i in old.neighbors:
                if i.val in neighbors:
                    clone = neighbors[i.val]
                else:
                    clone = traverse(i)
                newNode.neighbors.append(clone)
            return newNode     



        return traverse(node)


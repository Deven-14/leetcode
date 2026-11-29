class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        if edges[0][0] == edges[1][0]:
            return edges[0][0]
        elif edges[0][0] == edges[1][1]:
            return edges[0][0]
        else:
            return edges[0][1]


class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        return edges[0][0] if edges[0][0] == edges[1][0] or edges[0][0] == edges[1][1] else edges[0][1]

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def number_of_nodes(self, head):
        n = 0
        node = head
        while node != None:
            node = node.next
            n += 1
        return n
    
    def split(self, head, n):
        node = head
        first = head
        n -= 1
        while n:
            node = node.next
            n -= 1
        second = node.next
        node.next = None
        return first, second
    
    def split_each(self, head):
        l = []
        node = head
        while node:
            next = node.next
            node.next = None
            l.append(node)
            node = next
        
        return l

    def splitListToParts(self, head: ListNode | None, k: int) -> list[ListNode | None]:
        n = self.number_of_nodes(head)
        q, r = divmod(n, k)
        if q == 0:
            return self.split_each(head) + [None] * (k - n)
        
        l = []
        while k:
            if r:
                s = q + 1
                r -= 1
            else:
                s = q
            prefix, head = self.split(head, s)
            l.append(prefix)
            k -= 1
        
        return l

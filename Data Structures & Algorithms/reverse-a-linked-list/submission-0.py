# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None: return None

        lastNode = None
        node = head
        while(node is not None):
            nextNode = node.next
            node.next = lastNode
            lastNode = node
            node = nextNode
        return lastNode


        
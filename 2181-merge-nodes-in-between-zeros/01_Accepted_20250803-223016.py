# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        current = dummy
        sum_nodes = 0
        node = head.next

        while node:
            if node.val != 0:
                sum_nodes += node.val
            else:
                current.next = ListNode(sum_nodes)
                current = current.next
                sum_nodes = 0
            node = node.next

        return dummy.next
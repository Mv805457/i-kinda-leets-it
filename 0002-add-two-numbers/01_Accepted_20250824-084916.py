# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # Convert linked list to number
        def list_to_num(node):
            num, place = 0, 1
            while node:
                num += node.val * place
                place *= 10
                node = node.next
            return num

        n1 = list_to_num(l1)
        n2 = list_to_num(l2)

        total = n1 + n2

        # Convert number back to linked list
        dummy = ListNode(0)
        curr = dummy

        if total == 0:  # edge case
            return ListNode(0)

        while total > 0:
            digit = total % 10
            curr.next = ListNode(digit)
            curr = curr.next
            total //= 10

        return dummy.next

class Solution:
    def doubleIt(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def double_and_carry(node):
            if not node:
                return 0 
            carry = double_and_carry(node.next)
            new_val = node.val * 2 + carry
            node.val = new_val % 10
            return new_val // 10
        carry_from_head = double_and_carry(head)
        if carry_from_head > 0:
            new_head = ListNode(carry_from_head, head)
            return new_head
        else:
            return head
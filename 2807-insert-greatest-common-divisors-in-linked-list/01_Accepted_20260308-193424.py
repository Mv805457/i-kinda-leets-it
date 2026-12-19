# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def gcd(self, a, b):
        if(a==0 or b==0):
            return max(a, b)
        result = min(a, b)
        while result > 0:
            if a % result == 0 and b % result == 0:
                break
            result -= 1
        return result
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        c=head
        while(c.next):
            d=c.next
            new = self.gcd(c.val, d.val)
            gcd_node = ListNode(new)
            c.next=gcd_node
            gcd_node.next=d
            c=c.next.next
        return head

            
            
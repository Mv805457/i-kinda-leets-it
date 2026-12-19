class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        c=head
        while(c.next):
            d=c.next
            new =math.gcd(c.val, d.val)
            gcd_node = ListNode(new)
            c.next=gcd_node
            gcd_node.next=d
            c=c.next.next
        return head

            
            
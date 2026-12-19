
class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        a=set()
        c=headA
        while c:
            a.add(c)
            c=c.next 
        c=headB 
        while c: 
            if c in a: 
                return c 
            c=c.next
        return None
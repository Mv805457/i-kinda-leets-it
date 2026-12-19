# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        s=head
        i=0
        if not head:
            return head

        while(head.next):
            i+=1
            head=head.next
        head.next=s
        k=k%(i+1)
        t=i+1
        j=t-k
        for i in range(j):
            s=s.next
        dummy = ListNode()
        curr = dummy
        temp = s

        for i in range(t):
            curr.next = ListNode(temp.val)
            curr = curr.next
            temp = temp.next

        ans = dummy.next
        return ans
                
        
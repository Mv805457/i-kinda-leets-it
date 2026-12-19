# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next 101 3
class Solution:
    def getDecimalValue(self, head: Optional[ListNode]) -> int:
        a=head
        b=[]
        while(a!=None):
            b.append(a.val)
            a=a.next
        i=0
        k=len(b)-1
        for j in b:
            i=i+j*2**k
            k=k-1
        return i
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
def listToLinkedList(self, arr: list) -> Optional[ListNode]:
        if not arr:
            return None
        
        head = ListNode(arr[0]) 
        current = head
        for value in arr[1:]:  
            current.next = ListNode(value) 
            current = current.next   
        return head
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        result = []
        current = head
        while current:               # traverse node by node
            result.append(current.val)
            current = current.next  
        result.reverse()
        return listToLinkedList(self,result)
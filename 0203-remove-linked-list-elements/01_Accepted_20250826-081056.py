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
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        result = []
        current = head
        while current:             
            result.append(current.val)
            current = current.next 
        result = [x for x in result if x != val]
        return listToLinkedList(self,result)
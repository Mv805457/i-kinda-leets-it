# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
def listToLinkedList(self, arr: list) -> Optional[ListNode]:
        if not arr:   # if list is empty, return None
            return None
        
        head = ListNode(arr[0])  # first element becomes head
        current = head
        for value in arr[1:]:    # loop through remaining elements
            current.next = ListNode(value)  # create new node
            current = current.next          # move forward
        return head
class Solution:
    def removeNthFromEnd(self, head: ListNode, n: int) -> ListNode:
        result = []
        current = head
        while current:               # traverse node by node
            result.append(current.val)
            current = current.next   # move to next node
        del result[-n]
        return listToLinkedList(self,result)
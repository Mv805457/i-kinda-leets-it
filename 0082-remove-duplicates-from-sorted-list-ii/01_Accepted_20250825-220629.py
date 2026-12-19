# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

def listToLinkedList(arr: list) -> Optional[ListNode]:
    if not arr:
        return None
    head = ListNode(arr[0])
    current = head
    for value in arr[1:]:
        current.next = ListNode(value)
        current = current.next
    return head

class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Convert Linked List -> Python List
        result = []
        current = head
        while current:
            result.append(current.val)
            current = current.next

        # Keep only numbers that appear once
        from collections import Counter
        freq = Counter(result)
        rlist = [x for x in result if freq[x] == 1]

        # Convert back to Linked List
        return listToLinkedList(rlist)

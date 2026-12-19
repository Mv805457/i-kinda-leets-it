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
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        result = []
        current = head
        while current:
            result.append(current.val)
            current = current.next
        result.sort()
        return listToLinkedList(result)

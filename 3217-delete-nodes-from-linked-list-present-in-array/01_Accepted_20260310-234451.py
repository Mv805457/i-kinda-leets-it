class Solution:
    def modifiedList(self, nums: List[int], head: Optional[ListNode]) -> Optional[ListNode]:
        c = head
        prev = None
        s = 0
        nums = set(nums)
        while(c):
            if(c.val in nums and s == 0):
                head = head.next
                c = head
                prev = None
                continue
            if(c.val in nums and s != 0):
                prev.next = c.next
                c = c.next
                continue
            prev = c
            c = c.next
            s += 1
        return head
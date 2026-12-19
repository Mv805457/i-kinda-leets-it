class Solution:
    def swapNodes(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        l = 0
        f,c = None,head
        while c:
            l += 1
            if l == k:
                f = c
            c = c.next
        e = l - k + 1
        c = head
        for _ in range(e - 1):
            c = c.next
        s = c
        if f and s:
            f.val, s.val = s.val, f.val
        return head
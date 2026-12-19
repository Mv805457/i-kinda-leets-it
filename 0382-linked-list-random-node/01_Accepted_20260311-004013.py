class Solution:
    def length(self, head):
        s = 0
        while head:
            s += 1
            head = head.next
        return s
    def __init__(self, head: Optional[ListNode]):
        self.head = head
    def getRandom(self) -> int:
        ln = self.length(self.head)
        r = random.randint(0, ln-1)
        temp = self.head
        k = 0
        while k != r:
            temp = temp.next
            k += 1
        return temp.val
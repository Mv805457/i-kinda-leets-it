class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        a=[]
        b=head
        while(b!=None):
            a.append(b.val)
            b=b.next
        fp=a[:]
        fp.reverse()
        if(a==fp):
            return True
        else:
            return False
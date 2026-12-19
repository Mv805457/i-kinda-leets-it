# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeInBetween(self, list1: ListNode, a: int, b: int, list2: ListNode) -> ListNode:
        s=0
        c=list1
        d=list1
        if(a>0):
            while(d.next):
                s+=1
                d=d.next
                if(s<a):
                    c=c.next
                if(s>b):
                    break
            c.next=list2
            while(list2.next):
                list2=list2.next
            list2.next=d
            return list1
        else:
            while s <= b:
                d = d.next
                s += 1
            t = list2
            while t.next:
                t = t.next
            t.next = d
            return list2

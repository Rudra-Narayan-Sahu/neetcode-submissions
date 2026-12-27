# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy=ListNode(-1)
        carry=0
        curr=dummy
        while l1!=None or l2!=None:
            sum=carry
            if l1:
                sum+=l1.val
                l1=l1.next
            if l2:
                sum+=l2.val
                l2=l2.next
            carry=sum//10
            sumnew=sum%10
            curr.next=ListNode(sumnew)
            curr=curr.next
        if carry>0:
            curr.next=ListNode(carry)
        return dummy.next
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        temp=head
        count=0
        while temp!=None:
            count+=1
            temp=temp.next
            
        k=count-n
        if k==0:
            return head.next
        curr=head
        for i in range(1,k):
            curr=curr.next
        curr.next=curr.next.next
        return head
        
        
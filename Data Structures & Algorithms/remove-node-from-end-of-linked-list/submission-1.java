/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode() {}
 *     ListNode(int val) { this.val = val; }
 *     ListNode(int val, ListNode next) { this.val = val; this.next = next; }
 * }
 */

class Solution {
    public ListNode removeNthFromEnd(ListNode head, int n) {
        int count=countNode(head);
         if (n == count) {
            return head.next;
        }
        if (count == 1 && n == 1) return null;
        int res=count-n;
        ListNode temp=head;
        for(int i=1;i<res;i++){
            temp=temp.next;
        }
        temp.next=temp.next.next;
        return head;
    }
    private int countNode(ListNode head){
        if(head==null) return 0;
        ListNode temp=head;
        int co=0;
        while(temp!=null){
            co++;
            temp=temp.next;
        }
        return co;
    }
}

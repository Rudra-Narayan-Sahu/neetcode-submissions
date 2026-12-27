/**
 * Definition for a binary tree node.
 * public class TreeNode {
 *     int val;
 *     TreeNode left;
 *     TreeNode right;
 *     TreeNode() {}
 *     TreeNode(int val) { this.val = val; }
 *     TreeNode(int val, TreeNode left, TreeNode right) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */

class Solution {
    public boolean isBalanced(TreeNode root) {
        if(root==null) return true;
        int left=countNode(root.left);
        int right=countNode(root.right);
        int res=left-right;
        if(Math.abs(res)>1) return false;
        return isBalanced(root.left) && isBalanced(root.right);
    }
    private int countNode(TreeNode root){
        if(root==null) return 0;
        int left=countNode(root.left);
        int right=countNode(root.right);
        return Math.max(left,right)+1;
    }
}

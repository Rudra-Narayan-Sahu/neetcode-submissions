class Solution {
    public int longestConsecutive(int[] nums) {
        int n=nums.length;
        int current=1;
        Arrays.sort(nums);
        int mx=1;
        if(n==0){
            return 0;
        }
        for(int j=0;j<n-1;j++){
            if(nums[j]==nums[j+1]){
                continue;
            }
            if(nums[j]+1==nums[j+1]){
                current++;
            }
            else{
               mx=Math.max(current,mx);
               current=1;
            }
        }
        return Math.max(current,mx);
    }
}

class Solution {
    public int maxArea(int[] heights) {
     int left=0;
     int right=heights.length-1;
     int curr=0;
     int max_area=0;;
     while(left<right){
        int h=Math.min(heights[left],heights[right]);
        int w=right-left;
        curr=h*w;
        max_area=Math.max(curr,max_area);
        if(heights[left]<heights[right]){
            left++;
        }
        else{
            right--;
        }
        
     }
     return max_area;
    }
}

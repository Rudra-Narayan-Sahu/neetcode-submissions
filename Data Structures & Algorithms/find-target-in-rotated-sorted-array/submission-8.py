class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left,right=0,len(nums)-1
        while left<=right:
            mid=left+(right-left)//2
            if nums[mid]==target:
                return mid
            elif nums[left]<=nums[mid]:
                #left half is sorted
                if target>=nums[left] and target<nums[mid]:
                    #i found the target should be in this range only 
                    right=mid-1
                    
                else:
                    left=mid+1
            elif nums[mid]<nums[right]:
                #found the Right part is sorted
                if target>=nums[mid] and target<=nums[right]:
                    left=mid+1
                else:
                    right=mid-1
        return -1
            

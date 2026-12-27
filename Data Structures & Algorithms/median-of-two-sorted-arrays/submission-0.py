class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        n=len(nums1)
        m=len(nums2)
        newArray=[None]*(n+m)
        l1,l2=0,0
        i=0
        while l1<n and l2<m:
            if nums1[l1]<nums2[l2]:
                newArray[i]=nums1[l1]
                i+=1
                l1+=1
            else:
                newArray[i]=nums2[l2]
                i+=1
                l2+=1
        while l1<n:
            newArray[i]=nums1[l1]
            l1+=1
            i+=1
        while l2<m:
            newArray[i]=nums2[l2]
            i+=1
            l2+=1
        print(newArray)     
        if len(newArray)%2!=0:
            return newArray[(len(newArray)//2)]
        else:
            comp=(newArray[len(newArray)//2]+newArray[(len(newArray)//2)-1])/2
            return comp  
        
class Solution:
    def trap(self, height: List[int]) -> int:
        # lm = [0] * len(height)
        # rm = [0] * len(height)
        # lm[0] = height[0]
        # rm[-1] = height[-1]
        # for i in range(1, len(height)):
        #     lm[i] = max(lm[i-1], height[i])
        # for i in range(len(height) - 2, -1, -1):
        #     rm[i] = max(rm[i+1], height[i])
        # area = 0
        # for j in range(len(height)):
        #     area += min(lm[j], rm[j]) - height[j]
        # return area
        lm,rm=0,0
        l,r=0,len(height)-1
        area=0
        while l<=r:
            lm=max(lm,height[l])
            rm=max(rm,height[r])
            if lm<rm:
                area+=(lm-height[l])
                l+=1
            else:
                area+=(rm-height[r])
                r-=1
        return area

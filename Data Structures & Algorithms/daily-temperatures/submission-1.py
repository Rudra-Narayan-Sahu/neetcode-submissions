class Solution:
    def dailyTemperatures(self, nums: List[int]) -> List[int]:
        n=len(nums)
        stack=[]
        res=[0]*n
        for i,t in enumerate(nums):
            while stack and t>stack[-1][0]:
                stackT,stackIdx=stack.pop()
                res[stackIdx]=i-stackIdx
            stack.append((t,i))
        return res

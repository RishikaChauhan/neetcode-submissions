class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums=set(nums)
        mcount = 0
        for i in nums:
            if i-1 not in nums:
                count = 1
                j = i
                while j+1 in nums:
                    count+=1
                    j+=1
                mcount = max(mcount, count)
        return mcount
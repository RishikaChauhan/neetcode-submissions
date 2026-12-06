class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums=set(nums)
        mcount = 0
        for i in nums:
            if i-1 not in nums:
                count = 1
                # j = i
                while i+1 in nums:
                    count+=1
                    i+=1
                mcount = max(mcount, count)
        return mcount
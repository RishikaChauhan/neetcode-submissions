class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        pick = [False]*len(nums)
        def rec(i, ls, pick):
            nonlocal res
            if len(ls)==len(nums):
                res.append(ls.copy())
                return res
            for i in range(len(nums)):
                if not pick[i]:
                    ls.append(nums[i])
                    pick[i]=True
                    rec(i+1, ls, pick)
                    ls.pop()
                    pick[i]=False
        rec(0, [], pick)
        return res
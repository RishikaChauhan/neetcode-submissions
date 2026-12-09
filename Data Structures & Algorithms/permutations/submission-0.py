class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []

        def rec(i, cur, ):
            nonlocal res
            if len(cur)==len(nums):
                res.append(cur.copy())
                return
            for i in range(len(nums)):
                if nums[i] not in cur:
                    cur.append(nums[i])
                    rec(i+1, cur)
                    cur.pop()
        rec(0,[])
        return res
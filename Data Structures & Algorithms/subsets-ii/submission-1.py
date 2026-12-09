class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        s = set()
        nums.sort()
        def rec(i, cur):
            nonlocal res, s
            if tuple(cur) not in s:
                s.add(tuple(cur))
                res.append(cur.copy())
            for j in range(i,len(nums)):
                cur.append(nums[j])
                rec(j+1, cur)
                cur.pop()

        rec(0, [])
        return res

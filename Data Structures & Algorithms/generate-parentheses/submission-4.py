class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        stack = []
        res =[]
        def backtrack(openN, closeN):
            if openN==closeN==n:
                res.append("".join(stack))
                return
            if openN<n:
                stack.append("(")
                backtrack(openN+1, closeN)
                stack.pop()
            if closeN<openN:
                stack.append(")")
                backtrack(openN, closeN+1)
                stack.pop()
        backtrack(0,0)
        return res
        s = "("*n+")"*n
        res = []
        def fun(ss):
            while '()' in ss:
                ss = ss.replace("()","")
            return ss==""

        def rec(i, cur):
            nonlocal res
            if len(cur) ==2*n:
                t="".join(cur)
                if fun(t) and t not in res:
                    res.append(t)
                return
            for j in range(i,len(s)):
                cur.append(s[j])
                rec(j+1, cur)
                cur.pop()
        rec(0,[])
        return res


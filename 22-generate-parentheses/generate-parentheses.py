class Solution(object):
    def generateParenthesis(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        stack=[]
        result=[]
        def tryingallmethods(openb,closedb):
            if openb==closedb==n:
                result.append("".join(stack))
                return
            if openb<n:
                stack.append("(")
                tryingallmethods(openb+1,closedb)
                stack.pop()
            if closedb<openb:
                stack.append(")")
                tryingallmethods(openb,closedb+1)
                stack.pop()
        tryingallmethods(0,0)
        return result



        
        
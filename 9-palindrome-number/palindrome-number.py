class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        if x<0 and x/10==x:
            return False
        number=x
        reversed_no=0
        while number>0:
            reversed_no=reversed_no*10+number%10
            
            number=number/10
            

        return x==reversed_no

        
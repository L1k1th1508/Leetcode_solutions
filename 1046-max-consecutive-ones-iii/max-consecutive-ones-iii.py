class Solution(object):
    def longestOnes(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        
        n=len(nums)
        max_length=0
        left=0
        right=0
        count_zero=0
        while(right<n):
            if nums[right]!=0:
                length=right-left+1
                max_length=max(length,max_length)
                right=right+1
            else:
                count_zero=count_zero+1
                if count_zero>k:
                    while(count_zero>k and left<=right):
                        if nums[left]==0:
                            count_zero=count_zero-1
                        left=left+1
                if count_zero<=k:
                    
                    length=right-left+1
                    max_length=max(length,max_length)
                right=right+1
        return max_length
        



        
            
        
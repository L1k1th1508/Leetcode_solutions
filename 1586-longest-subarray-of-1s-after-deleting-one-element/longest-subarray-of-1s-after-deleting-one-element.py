class Solution(object):
    def longestSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n=len(nums)
        left=0
        right=0
        count_zero=0
        max_length=0
        while right<n:
            if nums[right]==0:
                count_zero=count_zero+1
                if count_zero>1:
                    while(count_zero>1 and left<=right):
                        if nums[left]==0:
                            count_zero=count_zero-1
                        left=left+1
                    
                if count_zero<=1:
                    length=right-left
                    max_length=max(length,max_length)
                right=right+1
            else:
                length=right-left
                max_length=max(length,max_length)
                right=right+1
        
        return max_length

        
class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        hash_map={}
        count=0
        for i in arr:
            hash_map[i]=hash_map.get(i,0)+1
        for i in arr:
            if hash_map[i]==1:
                count=count+1
            if count==k:
                return i
        return ""                
        
            
        
            
        

        
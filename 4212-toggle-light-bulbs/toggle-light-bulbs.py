class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        
        inner_map={}
        arr=[]

        for j in bulbs:
            inner_map[j]='off'
        for j in bulbs:
            if j in inner_map and inner_map[j]=='off':
                inner_map[j]='on'
            else:
                inner_map[j]='off'
        for i in inner_map:
            if inner_map[i]!='off':
                arr.append(i)
        a=sorted(arr)
        return a

            

    

        
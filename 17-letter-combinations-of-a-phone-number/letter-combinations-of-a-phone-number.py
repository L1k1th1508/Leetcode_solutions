class Solution(object):
    def letterCombinations(self, digits):
        """
        :type digits: str
        :rtype: List[str]
        """
        hash_map={
            "2":'abc',
            "3":'def',
            "4":'ghi',
            "5":'jkl',
            "6":'mno',
            "7":'pqrs',
            "8":'tuv',
            "9":'wxyz',
        }
        result=[]
        def combinations(i,possible_situation):
            if len(possible_situation)==len(digits):
                result.append(possible_situation)
                return 
            for char in hash_map[digits[i]]:
                combinations(i+1,possible_situation+char)
        combinations(0,"")
        return result

        
class Solution:
    def customSortString(self, order: str, s: str) -> str:
        sMap = {}
        result = []
        for char in s:
            if char not in sMap:
                sMap[char] = 0
            sMap[char] += 1

        for char in order:
            while char in sMap:
                result.append(char)
                sMap[char] -= 1
                if sMap[char] == 0:
                    del sMap[char]
        for key in sMap:
            while sMap[key] != 0:
                result.append(key)
                sMap[key] -= 1
        resultStr = "".join(result)


        return resultStr
        
        

        # two strings
        # all chars of order and unique
        # were sorted in custom way

        #permutate the chars of s so hey match the init custom sort of order
        # if x before y in order, that should be same in output
        # constructing from s

        #im thinking 
        # make a hashMap of s all chars

        #iterate through order whenever see a value in hashMap append to res
        # this keeps the order
        # we also need to append all s valyes that werent in order, we can do at end
        # so might mke sense to delete the hashmap key after finding above so at end we can append all remaining keys
        # o of n time o of n space for hashmap and res 
            
        
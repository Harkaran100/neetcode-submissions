class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # o of n time and o of n space
        # use hashmap instead of set
        maxLen = 0
        hashMap = {} # val and count
        left = 0
        right = 0
        while right < len(s):
            while right < len(s) and s[right] in hashMap:
                del hashMap[s[left]]
                left += 1
            if s[right] not in hashMap:
                hashMap[s[right]] = 1
                right +=1
            maxLen = max(maxLen,right - left) 
        return maxLen
            
            

        
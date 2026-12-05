class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) -1
        while right >= left: # haven't crossed
            while self.isAlpha(s[right]) == False and right >= left:
                right -= 1
            while self.isAlpha(s[left]) == False and right >= left:
                left += 1
            print(s[left],s[right])
            if (right < left):
                return True
            if s[left].lower() == s[right].lower():
                left +=1
                right -= 1
            else:
                return False
        return True

    
    
    def isAlpha(self,char):
        if (48 <= ord(char) <= 57) or (65 <= ord(char) <= 90) or (97 <= ord(char) <= 122):
            return True
        return False
        
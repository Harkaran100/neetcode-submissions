class Solution:
    def isValid(self, s: str) -> bool:
        closeToOpen = {
            ")":"(",
            "]":"[",
            "}":"{"
        }
        stack = []
        open = ["(","[","{"]

        for parentheses in s:
            if parentheses in open:
                stack.append(parentheses)
                print(parentheses)
            else: # close
                if stack and closeToOpen[parentheses] == stack[-1]:
                    stack.pop()
                else:
                    print("mismatch executed")
                    return False
        print("final Stack", stack)
        if stack:
            return False
        return True
            

        
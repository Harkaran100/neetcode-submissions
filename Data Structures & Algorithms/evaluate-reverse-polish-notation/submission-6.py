class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # divide to flor, output final eval
        # use stack, never put operators in only nums
        numberStack = []
        for token in tokens:
            if token == "+":
                secondVal = numberStack.pop()
                firstVal = numberStack.pop()

                result = firstVal + secondVal
                numberStack.append(result)
            elif token == "-":
                secondVal = numberStack.pop()
                firstVal = numberStack.pop()

                result = firstVal - secondVal
                numberStack.append(result)
            elif token == "*":
                secondVal = numberStack.pop()
                firstVal = numberStack.pop()

                result = firstVal * secondVal
                numberStack.append(result)
            elif token == "/":
                secondVal = numberStack.pop()
                firstVal = numberStack.pop()

                result = int(firstVal / secondVal)
                numberStack.append(result)
            else: # number
                numberStack.append(int(token))
        return int(numberStack[-1])

        
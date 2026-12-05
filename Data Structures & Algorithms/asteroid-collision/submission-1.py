class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for a in asteroids:
            survived = True
            while stack and stack[-1] > 0 and a < 0: # collision
                if abs(a) == stack[-1]: # both break
                    stack.pop()
                    survived = False
                    break
                elif stack[-1] > abs(a): # discard a
                    survived = False
                    break
                else: # incoming is bigger, we will compare against next
                    stack.pop()
            if survived:
                stack.append(a)
        return stack
        
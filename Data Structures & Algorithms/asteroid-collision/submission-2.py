class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for ast in asteroids:
            survived = True
            while stack and self.willCollide(stack[-1], ast):
                if abs(ast) == abs(stack[-1]):
                    stack.pop()
                elif abs(stack[-1]) < abs(ast):
                    stack.pop()
                    continue
                survived = False
                break
            
            if survived:
                stack.append(ast)
        return stack
    
    def willCollide(self, num1: int, num2: int) -> bool:
        return num1 > 0 and num2 < 0
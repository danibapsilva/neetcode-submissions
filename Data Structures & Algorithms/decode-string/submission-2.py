class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        for ch in s:
            if ch == ']': # encoded string in stack and we found end
                substr = ""
                while stack and stack[-1] != '[': # substr from prev found end to start
                    substr = stack.pop() + substr
                stack.pop()

                k = ""
                while stack and stack[-1].isdigit(): # for multi-digit #'s like 10
                    k = stack.pop() + k
                stack.append(substr * int(k))
            else:
                stack.append(ch)
            
        return "".join(stack)
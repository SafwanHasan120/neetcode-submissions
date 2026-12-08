class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        brackets = {')': '(', '}': '{', ']': '['}
        for char in s:
            if char in brackets and stack:
                if brackets[char] != stack[-1]:
                    return False
                stack.pop()
            else:
                stack.append(char)
        return True if not stack else False
        
                    
            
            

        


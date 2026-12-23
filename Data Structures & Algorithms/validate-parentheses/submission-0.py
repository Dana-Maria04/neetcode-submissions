class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for c in range(len(s)):
            if s[c] == "[" or s[c] == "{" or s[c] == "(":
                stack.append(s[c])
            elif len(stack) == 0:
                # the string starts with a closing bracket -> automatically invalid 
                return False
            else:
                top = stack[-1]
                if top == "(" and s[c] == ")":
                    stack.pop()
                elif top == "[" and s[c] == "]":
                    stack.pop()
                elif top == "{" and s[c] == "}":
                    stack.pop()
                else:
                    # the brackets don't match anymore
                    return False

        if len(stack) == 0:
            return True
        
        return False
        

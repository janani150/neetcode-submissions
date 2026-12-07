class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        income = ['{', '[', '(']

        for i in range(len(s)):

            if s[i] in income:
                stack.append(s[i])

            else:
                if not stack:
                    return False

                if s[i] == '}' and stack[-1] == '{':
                    stack.pop()

                elif s[i] == ']' and stack[-1] == '[':
                    stack.pop()

                elif s[i] == ')' and stack[-1] == '(':
                    stack.pop()

                else:
                    return False

        return len(stack) == 0
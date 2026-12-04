from collections import deque

class Solution:
    def isValid(self, s: str) -> bool:
        stack = deque()
        for c in s:
            # Handle appending
            if c in {'(', '{', '['}:
                stack.append(c)
                continue

            # Handle removing
            if len(stack) == 0:
                return False
            top_char = stack.pop()
            valid_paren = top_char == '(' and c == ')'
            valid_squiggle = top_char == '{' and c == '}'
            valid_bracket = top_char == '[' and c == ']'
            if not (valid_paren or valid_squiggle or valid_bracket):
                return False
        if len(stack) == 0:
            return True
        return False

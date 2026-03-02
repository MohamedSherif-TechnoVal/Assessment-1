def valid_parentheses(s):
    stack = []
    matching = {')': '(', ']': '[', '}': '{'}
    
    for char in s:
        if char in '([{':
            stack.append(char)
        elif char in ')]}':
            if len(stack) == 0:
                return False
            if stack[-1] != matching[char]:
                return False
            stack.pop()
    
    return len(stack) == 0

print(valid_parentheses("()[]{}"))
print(valid_parentheses("(]"))
print(valid_parentheses("([)]"))
print(valid_parentheses("{[]}"))
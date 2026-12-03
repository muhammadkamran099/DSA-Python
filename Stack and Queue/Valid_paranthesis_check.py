def isValid(s):
    stack = []
    for bracket in s:
        if bracket == "(" or bracket == "{" or bracket == "[":
            stack.append(bracket)
        else:
            if not stack:
                return False
            ch = stack.pop()
            if (
                (bracket == ")" and ch == "(")
                or (bracket == "}" and ch == "{")
                or (bracket == "]" and ch == "[")
            ):
                continue
            else:
                return False
    return len(stack) == 0
    
s = "[{()}]"

print(isValid(s))
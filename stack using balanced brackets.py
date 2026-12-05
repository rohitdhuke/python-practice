def checkBalanced(inputStr):
    stack = []

    pairs = {
        ')': '(',
        ']': '[',
        '}': '{'
    }

    for i in inputStr:

        if i in "([{":
            stack.append(i)

        elif i in ")]}":

            if len(stack) == 0:
                return False

            if stack[-1] == pairs[i]:
                stack.pop()
            else:
                return False

    return len(stack) == 0


print(checkBalanced("({[]})"))
print(checkBalanced("([)]"))
print(checkBalanced("((())"))
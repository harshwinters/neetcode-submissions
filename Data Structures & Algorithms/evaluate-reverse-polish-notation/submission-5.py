class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in tokens:
            if i == "+":
                num1, num2 = stack.pop(), stack.pop()
                result = num2 + num1
                stack.append(result)
            elif i == "-":
                num1, num2 = stack.pop(), stack.pop()
                result = num2 - num1
                stack.append(result)
            elif i == "*":
                num1, num2 = stack.pop(), stack.pop()
                result = num2 * num1
                stack.append(result)
            elif i == "/":
                num1, num2 = stack.pop(), stack.pop()
                result = int(num2 / num1)
                stack.append(result)
            else:
                stack.append(int(i))
        print(stack)
        return stack[-1]
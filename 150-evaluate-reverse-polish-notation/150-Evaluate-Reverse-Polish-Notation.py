class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
         stack = []

         for i in tokens:
            if i in ['+', '-', '*', '/']:
                b = stack.pop()
                a = stack.pop()

                if i == "+":
                    result = a + b
                elif i == "-":
                    result = a - b
                elif i == "*":
                    result = a * b
                elif i == "/":
                    result = int(a / b)

                stack.append(result)

            else:
                stack.append(int(i))

         return stack[0]


        
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for t in tokens:
            try:
                stack.append(int(t))
            except:
                if len(stack) < 2:
                    continue
                n1, n2 = stack.pop(), stack.pop()

                if t == "+":
                    stack.append(n1 + n2)
                elif t == "-":  
                    stack.append(n2 - n1)
                elif t == "*":
                    stack.append(n2 * n1)
                else:
                   stack.append(int(n2/n1))


        return stack[-1]
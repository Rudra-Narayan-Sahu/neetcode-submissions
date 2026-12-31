class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for ch in tokens:
            if ch in {"+", "-", "*", "/"}:
                a = int(stack.pop())
                b = int(stack.pop())
                if ch == "+":
                    stack.append(b + a)
                elif ch == "-":
                    stack.append(b - a)
                elif ch == "*":
                    stack.append(b * a)
                else:
                    stack.append(int(b / a))
            else:
                stack.append(int(ch))
        return stack[0]
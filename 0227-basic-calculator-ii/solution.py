class Solution:
    def calculate(self, s: str) -> int:
        total = 0
        last = 0
        num = 0
        op = "+"
        n = len(s)

        for i, ch in enumerate(s):
            if "0" <= ch <= "9":
                num = num * 10 + (ord(ch) - 48)
            if (ch in "+-*/") or i == n - 1:
                if op == "+":
                    total += last
                    last = num
                elif op == "-":
                    total += last
                    last = -num
                elif op == "*":
                    last *= num
                elif op == "/":
                    last = int(last / num)
                op = ch
                num = 0

        return total + last


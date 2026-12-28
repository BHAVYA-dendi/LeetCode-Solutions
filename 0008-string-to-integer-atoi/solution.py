class Solution:
    def myAtoi(self, s: str) -> int:
        n = len(s)
        i = 0
        while i < n and s[i] == " ":
            i += 1
        sign = 1
        if i < n and s[i] in "+-":
            sign = -1 if s[i] == "-" else 1
            i += 1
        val = 0
        limit = 2147483647 if sign == 1 else 2147483648
        while i < n and "0" <= s[i] <= "9":
            val = val * 10 + (ord(s[i]) - 48)
            if val >= limit:
                return sign * limit
            i += 1
        return sign * val


class Solution:
    def pushDominoes(self, dominoes):
        s = 'L' + dominoes + 'R'
        ans = []
        prev = 0

        for i in range(1, len(s)):
            if s[i] == '.':
                continue

            middle = i - prev - 1

            if prev > 0:
                ans.append(s[prev])

            if s[prev] == s[i]:
                ans.append(s[prev] * middle)
            elif s[prev] == 'L' and s[i] == 'R':
                ans.append('.' * middle)
            else:
                ans.append('R' * (middle // 2))
                if middle % 2:
                    ans.append('.')
                ans.append('L' * (middle // 2))

            prev = i

        return ''.join(ans)

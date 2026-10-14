class Solution:
    def compress(self, chars):
        i = write = 0

        while i < len(chars):
            ch = chars[i]
            j = i

            while j < len(chars) and chars[j] == ch:
                j += 1

            chars[write] = ch
            write += 1

            if j - i > 1:
                for c in str(j - i):
                    chars[write] = c
                    write += 1

            i = j

        return write

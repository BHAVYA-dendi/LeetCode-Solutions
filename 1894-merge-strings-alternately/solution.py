class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        n = min(len(word1), len(word2))
        out = [ch for pair in zip(word1, word2) for ch in pair]
        out.append(word1[n:])
        out.append(word2[n:])
        return "".join(out)


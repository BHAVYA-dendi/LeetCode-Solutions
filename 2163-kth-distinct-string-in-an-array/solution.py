from collections import Counter
from typing import List

class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        for s, freq in Counter(arr).items():
            if freq == 1:
                k -= 1
                if k == 0:
                    return s
        return ""


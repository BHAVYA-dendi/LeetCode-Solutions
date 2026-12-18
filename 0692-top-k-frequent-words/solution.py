from collections import Counter
import heapq
from typing import List


class Solution:

  def topKFrequent(self, words: List[str], k: int) -> List[str]:
    counts = Counter(words)
    return heapq.nsmallest(
        k, counts.keys(), key=lambda word: (-counts[word], word)
    )


from itertools import groupby

class Solution:
    def strongPasswordChecker(self, pw: str) -> int:
        need = 3 - sum((any(c.islower() for c in pw), any(c.isupper() for c in pw), any(c.isdigit() for c in pw)))
        runs = [sum(1 for _ in g) for _, g in groupby(pw)]
        fix = sum(r // 3 for r in runs)
        cut, m0, m1 = max(0, len(pw) - 20), sum(r >= 3 and r % 3 == 0 for r in runs), sum(r >= 3 and r % 3 == 1 for r in runs)
        rem = max(0, fix - min(cut, m0) - min(max(0, cut - m0) // 2, m1) - max(0, cut - m0 - 2 * m1) // 3)
        return max(6 - len(pw), need, fix) if len(pw) < 6 else (max(need, fix) if len(pw) <= 20 else cut + max(need, rem))


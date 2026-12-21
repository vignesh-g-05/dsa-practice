from collections import defaultdict


class Solution:
    def hasDuplicate(self, nums: list[int]) -> bool:
        freq_map = defaultdict[int, bool](bool)

        for n in nums:
            if n in freq_map:
                return True
            freq_map[n] = True

        return False

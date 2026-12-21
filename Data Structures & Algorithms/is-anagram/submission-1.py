from collections import defaultdict


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        freq_map_1 = defaultdict[str, int](int)
        freq_map_2 = defaultdict[str, int](int)

        for i in range(len(s)):
            freq_map_1[s[i]] += 1
            freq_map_2[t[i]] += 1

        for k, v in freq_map_1.items():
            if freq_map_2.get(k) != v:
                return False

        return True

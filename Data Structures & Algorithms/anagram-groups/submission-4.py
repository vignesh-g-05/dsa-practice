from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        anagram_group = defaultdict[str, list[str]](list)
        for s in strs:
            key = [0] * 26
            for c in s:
                key[ord(c) - ord("a")] += 1
            anagram_group[str(key)].append(s)
        return list(anagram_group.values())

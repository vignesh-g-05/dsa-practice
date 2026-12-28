from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        anagram_group = defaultdict[str, list[str]](list)
        for s in strs:
            key = "".join(sorted(s))
            anagram_group[key].append(s)
        return list(anagram_group.values())

from collections import defaultdict


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq_dict = defaultdict[int, int](int)
        for n in nums:
            freq_dict[n] += 1

        st = [x[0] for x in sorted(freq_dict.items(), key=lambda x: x[1], reverse=True)]

        return st[0:k]
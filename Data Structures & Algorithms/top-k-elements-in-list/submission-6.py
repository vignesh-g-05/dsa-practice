from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq = defaultdict(int)

        for num in nums:
            freq[num] += 1

        bucket = [[] for _ in range(len(nums) + 1)]

        for num, count in freq.items():
            bucket[count].append(num)

        result = []

        for items in reversed(bucket):
            for num in items:
                result.append(num)

                if len(result) == k:
                    return result
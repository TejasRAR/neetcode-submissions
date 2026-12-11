class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = {}
        freq = [[] for i in range(len(nums) + 1)]

        for num in nums:
            n[num] = 1 + n.get(num, 0)

        for num,cnt in n.items():
            freq[cnt].append(num)

        res = []

        for r in range(len(freq) - 1, -1, -1):
            for num in freq[r]:
                res.append(num)

            if len(res) == k:
                return res 

    
        
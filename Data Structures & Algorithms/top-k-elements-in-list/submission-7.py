class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numsMap = {}
        freq = [[] for _ in range(len(nums) + 1)]
        
        
        for num in nums:
            numsMap[num] = 1 + numsMap.get(num, 0)
        
        for num,cnt in numsMap.items():
            freq[cnt].append(num)

        res = []

        for r in range(len(freq) - 1, 0, -1):

            for num in freq[r]:
                res.append(num)

            if len(res) == k:
                return res 

        
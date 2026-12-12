class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strsMap = defaultdict(list)
        res = []

        for s in strs:
            count = [0] * 26

            for c in s:
                count[ord(c) - ord('a')] += 1

            strsMap[tuple(count)].append(s)

        

        return list(strsMap.values())



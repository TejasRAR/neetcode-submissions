class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        count = 0
        sSet = {}
        for r in range(len(s)):
            sSet[s[r]] = 1 + sSet.get(s[r], 0)

            if (r - l + 1) - max(sSet.values()) > k:
                sSet[s[l]] -= 1
                l += 1
            count = max(count, r - l + 1)

        return count 
            
                
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        from collections import defaultdict
        if len(s) != len(t):
            return False
        
        sDict = defaultdict(int)
        for char in s:
            sDict[char] += 1

        for char in t:
            if char in sDict:
                sDict[char] -= 1
        
        for freq in sDict.values():
            if freq != 0:
                return False
        return True
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
    
        final = {}
        for i in strs:
            final.setdefault("".join(sorted(i)), []).append(i)

        return list(final.values())
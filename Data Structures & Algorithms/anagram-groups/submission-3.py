class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
    
        final = defaultdict(list)
        for i in strs:
            key = "".join(sorted(i))
            final[key].append(i)

        return list(final.values())
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
    
        final = {}
        for i in strs:
            if "".join(sorted(i)) not in final:
                final["".join(sorted(i))] = [i]
            else:
                final["".join(sorted(i))].append(i)
        
        return list(final.values())
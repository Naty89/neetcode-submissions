class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
    
        final = {}
        for i in range(len(strs)):
            if "".join(sorted(strs[i])) not in final:
                final["".join(sorted(strs[i]))] = [strs[i]]
            else:
                final["".join(sorted(strs[i]))].append(strs[i])
        
        return list(final.values())
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        checkerS = {}
        checkerT = {}
        if len(s) != len(t):
            return False
        
        for i, k in zip(s, t):
            if i not in list(checkerS.keys()):
                checkerS[i] = s.count(i)
            if k not in list(checkerT.keys()):
                checkerT[k] = t.count(k)
        
        return dict(sorted(checkerS.items())) == dict(sorted(checkerT.items()))
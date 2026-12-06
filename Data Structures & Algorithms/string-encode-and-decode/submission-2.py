class Solution:

    def encode(self, strs: List[str]) -> str:
        final = ''
        for i in strs:
            final = final + i + '`'
        return final

    def decode(self, s: str) -> List[str]:
        final = []
        tempStr = ''
        for i in s:
            if i != '`':
                tempStr = tempStr+i
            else:
                final.append(tempStr)
                tempStr = ''
        
        return final

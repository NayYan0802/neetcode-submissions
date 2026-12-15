class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ''
        for i in range(len(strs)):
            s += strs[i]
        for i in range(len(strs) - 1, -1, -1):
            s += '#'
            s += chr(len(strs[i]))
        return s

    def decode(self, s: str) -> List[str]:
        res = []
        m = 0
        n = len(s)-1
        while m < n:
            index = n
            while s[index] != '#':
                index -= 1
            num = s[index+1:n+1]
            length = ord(num)
            res.append(s[m:m+length])
            n = index-1
            m += length
        return res


        
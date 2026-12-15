class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = defaultdict(list)
        for _str in strs:
            count = [0] * 26
            for c in _str:
                count[ord(c)-ord('a')] += 1
            result[tuple(count)].append(_str)
        return list(result.values())
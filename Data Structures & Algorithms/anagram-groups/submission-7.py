class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = defaultdict(list)
        for _str in strs:
            key = tuple(sorted(_str))
            result[key].append(_str)
        return list(result.values())
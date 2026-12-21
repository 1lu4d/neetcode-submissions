class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        a = defaultdict(list)
        for k in strs:
            b = "".join(sorted(k))
            a[b].append(k)
        return list(a.values())
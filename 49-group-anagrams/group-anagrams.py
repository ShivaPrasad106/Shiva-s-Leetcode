class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d={}
        for i in strs:
            s1="".join(sorted(i))
            if s1 in d:
                d[s1].append(i)
            else:
                d[s1]=[i]
        return list(d.values())
        
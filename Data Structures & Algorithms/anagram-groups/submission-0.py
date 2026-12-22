class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # for every word in the list compute the signature (it's sorted format)
        #  and compare it with other words add it to answer
        #  the answer is a hashtable where the key is the signature and the value
        #  are the list of word with taht signature

        ans = {}

        for i in range(len(strs)):
            signature  = "".join(sorted(strs[i]))
            if(signature not in ans):
                ans[signature] = [strs[i]]
            else:
                ans[signature].append(strs[i])

        return list(ans.values())
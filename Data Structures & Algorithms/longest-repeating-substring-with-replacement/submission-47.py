class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l,res = 0,0
        curr_max = 0
        count = [0]*26
        for r in range(len(s)):
            count[ord(s[r])-ord('A')]+=1
            curr_max = max(curr_max,max(count))
            while r-l+1-curr_max>k:
                count[ord(s[l])-ord('A')]-=1
                curr_max = max(curr_max,max(count))
                l+=1
            res = max(res,r-l+1)
        return res

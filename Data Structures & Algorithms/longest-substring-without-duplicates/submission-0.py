class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        ret = 0
        l_index = 0 
        r_index = 0
        seen_chars = set() 

        for r_index, ch in enumerate(s):
            while ch in seen_chars: 
                seen_chars.remove(s[l_index])
                l_index += 1
            
            seen_chars.add(ch)
            ret = max(ret, r_index - l_index + 1)

        return ret 

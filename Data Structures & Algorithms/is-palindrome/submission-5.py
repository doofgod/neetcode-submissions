class Solution:
    
    def isPalindrome(self, s: str) -> bool:
        new_s = self.clean(s)
        
        for i in range(0, len(new_s)):
            if new_s[i] != new_s[ (i+1) * -1]:
                return False
        return True

    def clean(self, s: str) -> str:
        import string

        new = ''
        for val in s: 
            new_val = val.lower()
            if ('0' <= new_val <= '9') or \
            ('a' <= new_val <= 'z'): 
                new += new_val     
        
        return new
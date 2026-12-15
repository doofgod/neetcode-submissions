class Solution:

    def encode(self, strs: List[str]) -> str:
        ret = ''
        SEPARATOR = '#'
        for word in strs:
            ret += str(len(word)) + SEPARATOR + word
        return ret

    def decode(self, s: str) -> List[str]:

        ret = []
        counter_string = ''
        i = 0

        while i < len(s):
            if s[i] == '#':
                ret.append(s[i+1:i+1 + int(counter_string)])
                i += int(counter_string) 
                counter_string = ''
            else:
                counter_string += s[i]
            i += 1

        return ret


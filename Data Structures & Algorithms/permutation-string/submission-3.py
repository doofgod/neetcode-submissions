class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        # creat a dict of letters in s1 
        # then iterate over s2 
        # create a copy of that dict (or count up) 
        # and if we find any violations, we break and move on. 
        # if we can compelte s1 (we can just keep track of substr length), then we return true
        # otherwise return false

        # dict of characters in s1 
        s1_dict = {}
        
        for s1_character in s1:
            s1_dict[s1_character] = s1_dict.get(s1_character, 0) + 1

        for index, char in enumerate(s2): 
            if char in s1_dict.keys() and index <= len(s2) -len(s1):
                curr_len = 0 
                curr_dict = s1_dict.copy()

                while True: 
                    #print(curr_dict)
                    #print(s2[index + curr_len])
                    if s2[index + curr_len] not in curr_dict.keys() or curr_dict[s2[index + curr_len]] == 0:
                        break
                    if curr_len == len(s1) -1 :
                        return True 
                    curr_dict[s2[index + curr_len]] -= 1
                    curr_len += 1
                    
        return False
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        from collections import defaultdict

        like_words = defaultdict(list)

        for word in strs: 
            letter_count = defaultdict(int)
            for letter in word:
                letter_count[letter] += 1
            
            letter_arr =[]
            for key, value in letter_count.items():
                letter_string = str(key) + str(value)
                letter_arr.append(letter_string)
            

            letter_string = ''.join(sorted(letter_arr))
            like_words[letter_string].append(word)
        
        return [val for val in like_words.values()]
        

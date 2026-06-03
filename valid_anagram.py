class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict_s = {}
        dict_t = {}

        for letter_s in s:
            if letter_s in dict_s:
                dict_s[letter_s] += 1
            else:
                dict_s[letter_s] = 0
        
        for letter_t in t:
            if letter_t in dict_t:
                dict_t[letter_t] += 1
            else:
                dict_t[letter_t] = 0
        
        return dict_s == dict_t
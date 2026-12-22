class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        hashmap = dict()
        for character in s:
            hashmap[character] = hashmap.get(character, 0) + 1
        
        for letter in t:
            if letter in hashmap:
                hashmap[letter] -= 1
                if hashmap[letter] < 0:
                    return False
            else:
                return False
        
        return True
            

        
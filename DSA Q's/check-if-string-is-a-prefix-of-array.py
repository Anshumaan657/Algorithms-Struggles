class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        i = 0
        n = len(s)
        
        for word in words:
            end = i + len(word)
            if end > n or s[i:end] != word:
                return False
            i = end
            if i == n:
                return True
                
        return False

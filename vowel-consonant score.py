class Solution:
    def vowelConsonantScore(self, s: str) -> int:
        vowels = set("aeiou")
        v = sum(char in vowels for char in s)
        c = sum(char.isalpha() for char in s) - v
        return math.floor(v / c) if c > 0 else 0

class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:
        alphabet = [0]*26
        for index in range(len(word1)):
            alphabet[ord(word1[index]) - 97] += 1
            alphabet[ord(word2[index]) - 97] -= 1
        return min(alphabet) >= -3 and max(alphabet) <= 3

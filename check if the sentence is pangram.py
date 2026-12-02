class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        alphabet=set(sentence)
        if len(alphabet)==26:
            return True
        else:
            return False

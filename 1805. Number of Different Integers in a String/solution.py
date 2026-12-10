class Solution:
    def numDifferentIntegers(self, word: str) -> int:
        replaced_word = [' ' if char.isalpha() else char for char in word]
        replaced_word_str = ''.join(replaced_word)
        return len(set(int(num) for num in replaced_word_str.split()))
class Solution:
    def monotoneIncreasingDigits(self, n: int) -> int:
        digits = list(int(ele) for ele in str(n))
        l = len(digits)
        i = l - 2

        while i >= 0:
            if not any(digits[j] < digits[i] for j in range(i + 1, l)):
                i -= 1
                continue
            
            digits[i] -= 1
            digits[i+1:] = [9] * (l - i - 1)
            i -= 1
        
        return int("".join(str(ele) for ele in digits))
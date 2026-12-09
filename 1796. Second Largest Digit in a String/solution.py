class Solution:
    def secondHighest(self, s: str) -> int:
        
        for i in range(9, -1, -1):
            if str(i) not in s:
                continue
            for i in range(i-1, -1, -1):
                if str(i) in s:
                    return i
            break
    
        return -1
class Solution:
    def maxAscendingSum(self, nums: list[int]) -> int:
        max_sum = 0
        curr_sum = 0
        prev_num = float('inf')

        for num in nums:
            if num <= prev_num:
                curr_sum = num
            else:
                curr_sum += num
            prev_num = num
            if curr_sum > max_sum:
                max_sum = curr_sum
        
        return max_sum
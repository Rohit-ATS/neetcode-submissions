class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        count = 0
        maximumStreak = 0
        for num in nums:
            if num == 1:
                count += 1
                maximumStreak = max(maximumStreak, count)
            else:
                count = 0
        
        return maximumStreak
class Solution:
    def canJump(self, nums: List[int]) -> bool:
# In this problem, instead of checking from each index that if we can reach the last index, we can reverse the problem and initialize last index as goal and iterate from second last index of the array till the first element. 

# At each value we check if value and its index is greater or equal to goal. If yes, then that index is our new goal. at the end we check if the goal has index 0. If yes, then that means we can reach the last index from every index. 
        goal = len(nums) - 1

        for i in range(len(nums)-2, -1, -1):
            if nums[i] + i >= goal:
                goal = i
        if goal == 0:
            return True
        return False
        
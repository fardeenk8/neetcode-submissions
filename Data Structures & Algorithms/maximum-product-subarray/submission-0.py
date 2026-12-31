class Solution:
    def maxProduct(self, nums: List[int]) -> int:
# This problem is a bit different from the max subarray sum, while calculating product, at every iteration the max and min product can change drastically due to which for every iteration we have to check the current num and max product and min product simultaneously.

        # new_max = max(nums[i], max_product * nums[i], min_product * nums[i])
        # new_min = min(nums[i], max_product * nums[i], min_product * nums[i])

# We need to preserve previous min & max value for which we use temp variable.

        max_product = nums[0]
        min_product = nums[0]
        result = nums[0]

        for i in range(1, len(nums)):
            num = nums[i]

            temp_max = max(num, max_product * num, min_product * num)
            temp_min = min(num, max_product * num, min_product * num)

            max_product = temp_max
            min_product = temp_min

            result = max(result, max_product)
        return result


        
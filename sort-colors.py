class Solution:
    def sortColors(self, nums: List[int]) -> None:
        zero = nums.count(0)
        one = nums.count(1)
        two = nums.count(2)

        index = 0

        for i in range(zero):
            nums[index] = 0
            index += 1

        for i in range(one):
            nums[index] = 1
            index += 1

        for i in range(two):
            nums[index] = 2
            index += 1

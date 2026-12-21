class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        my_list = set()

        for k in nums:
            if k in my_list:
                return True
            else:
                my_list.add(k)
        return False

print(Solution().hasDuplicate(nums=[1,2,3,4,5,6,7,8,9,10]))
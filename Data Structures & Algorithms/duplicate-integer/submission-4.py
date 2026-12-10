class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # found = False
        # for i in range(len(nums)):
        #     if not found:
        #         for j in range(i+1, len(nums)):
        #             if nums[j] == nums[i]:
        #                 return True
        # return found

        # return len(set(nums))<len(nums)
        
        # seen =set()
        # for num in nums:
        #     if num in seen:
        #         return True
        #     seen.add(num)
        # return False
        return len(set(nums))< len(nums)
            
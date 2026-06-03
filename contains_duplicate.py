class Solution:
    def hasDuplicate(self, nums: list[int]) -> bool:
        # A dictionary storing the number of times
        # we have seen something.
        dict_store = {}

        for num in nums:
            # If we have never seen this number before
            if num not in dict_store:
                # We have seen it once
                dict_store[num] = 1
            else:  # We have seen it before
                return True

        return False
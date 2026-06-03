class Solution(object):
    def singleNumber(self, nums: list[int]) -> int:
        """
        Given a non-empty array of integers nums, every element appears
        twice except for one. Find that single one.

        Input: nums = [2,2,1]
        Output: 1

        Input: nums = [4,1,2,1,2]
        Output: 4

        Input: nums = [1]
        Output: 1
        """
        dict_store = {}
        for number in nums:
            # If we've never seen that number before
            if number not in dict_store:
                dict_store[number] = 1
            else:  # We've seen it
                dict_store[number] += 1

        for num in dict_store:
            if dict_store[num] == 1:
                return num
            
if __name__ == "__main__":
    sol = Solution()
    print(sol.singleNumber([2,2,1]))
    print(sol.singleNumber([4,1,2,1,2]))
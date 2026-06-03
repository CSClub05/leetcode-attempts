class Solution(object):
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        """
        Returns the index of the numbers in <nums> that
        when added up together forms <target>
        """
        list_to_return = []

        # Stores [number: index] pairs
        dict_store = {}
        for i in range(len(nums)):
            # If target - x is already in our dictionary, then we've seen it
            inverse = target - nums[i]
            if inverse in dict_store:
                list_to_return.append(dict_store[inverse])
                list_to_return.append(i)
                return list_to_return
            else:
                dict_store[nums[i]] = i

if __name__ == "__main__":
    sol = Solution()
    print(sol.twoSum([2, 7, 11, 15], 9))
    print(sol.twoSum([3, 2, 4], 6))

    
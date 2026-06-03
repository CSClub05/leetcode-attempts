class Solution(object):
    def addDigits(self, num: int) -> int:
        """
        Given an integer num, repeatedly add all its digits until the result has only one digit, and return it.

        Example 1:
        Input: num = 38
        Output: 2
        Explanation: The process is
        38 --> 3 + 8 --> 11
        11 --> 1 + 1 --> 2 
        Since 2 has only one digit, return it.

        Example 2:
        Input: num = 0
        Output: 0

        >>> sol = Solution()
        >>> sol.addDigits(38)
        2

        >>> sol.addDigits(123)
        6
        """
        
        # Base Case
        if num == 0:
            return 0

        num_into_str = str(num)
        lst_form = []
        for digit in num_into_str:
            lst_form.append(digit)

        # Continued BC
        if len(lst_form) == 1:
            return num

        sum = 0
        for digit_add in lst_form:
            sum += int(digit_add)

        return self.addDigits(sum)
    

if __name__ == "__main__":
    import doctest
    doctest.testmod()

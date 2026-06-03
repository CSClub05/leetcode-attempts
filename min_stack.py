class MinStack:
    """
    Design a stack that supports push, pop, top, and retrieving the minimum element in constant time.

    You must implement a solution with O(1) time complexity for each function.
    """
    # Private Attributes:
    # _lst: A list containing the items in the stack
    # _min: A variable to keep track of the minimum element of this stack.
    # _min_history: Logs every item that became a minimum element of this stack.

    _lst: list
    _min: int
    _min_history = list

    def __init__(self) -> None:
        """
        Initializes the stack object.
        """
        self._lst = []
        self._min = float('inf')
        self._min_history = []

    def push(self, val: int) -> None:
        """
        Pushes the element val onto the stack.
        """
        self._lst.append(val)
        if self._min >= val:
            self._min = val  # We have found a new minimum element.
            self._min_history.append(val)
        
    def pop(self) -> None:
        """
        Removes the element on the top of the stack.

        Precondition: The stack is not empty.
        """
        if len(self._lst) == 1:
            self._lst.pop()
            self._min_history.pop()
            self._min = float('inf')
            return None

        # If the item we are popping is the minimum
        if self._lst[-1] == self._min:
            self._min_history.pop()
            self._min = self._min_history[-1]
        
        # Pop regardless of whether or not the top of
        # the stack was the minimum. (always run)
        self._lst.pop()

    def top(self) -> int:
        """
        Gets the top element of the stack.

        Precondition: The stack is not empty.
        """
        return self._lst[-1]
        
    def getMin(self) -> int:
        """
        Retrieves the minimum element in the stack.

        Precondition: The stack is not empty.
        """
        return self._min


if __name__ == "__main__":
    s = MinStack()
    s.push(5)
    s.push(5)
    s.push(4)
    s.push(6)
    s.push(9)
    s.push(2)
    print(s._min_history)
    
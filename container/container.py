class ListNode:
    def __init__(self, value: [int] = 0):
        self.value = value
        self.next = None


class Container:
    
    """
    A container of integers that should support
    addition, removal, and search for the median integer
    """
    
    def __init__(self):
        self.head = None
    
    def printList(self):
        curr = self.head
        while curr:
            print(curr.value)
            curr = curr.next

    def add(self, value: int) -> None:
        """
        Adds the specified value to the container

        :param value: int
        """
        # TODO: implement this method
        if self.head is None:
            self.head = ListNode(value)
            return self.head
        
        prev = self.head
        curr = prev.next
        
        if value < prev.value:
            tempNode = self.head
            self.head = ListNode(value)
            self.head.next = tempNode
        else:
            while curr and curr.value < value:
                prev = prev.next
                curr = curr.next
            
            tempNode = curr
            prev.next = ListNode(value)
            prev.next.next = tempNode
                
    def delete(self, value: int) -> bool:
        """
        Attempts to delete one item of the specified value from the container

        :param value: int
        :return: True, if the value has been deleted, or
                 False, otherwise.
        """
        if self.head is None:
            return False
        
        prev = self.head
        curr = prev.next
        deleted = False
        
        if curr is None and prev.value == value:
            self.head = None
            return True
        elif curr and prev.value == value:
            self.head = curr
            return True
        else:
            while curr:
                if curr.value == value:
                    tempNode = curr.next
                    prev.next = tempNode
                    deleted = True
                    break
                prev = prev.next
                curr = curr.next
                
        return False if deleted is False else True

    def get_median(self) -> int:
        """
        Finds the container's median integer value, which is
        the middle integer when the all integers are sorted in order.
        If the sorted array has an even length,
        the leftmost integer between the two middle 
        integers should be considered as the median.

        :return: The median if the array is not empty, or
        :raise:  a runtime exception, otherwise.
        """
        # TODO: implement this method
        if self.head is None:
            raise RuntimeError("Could not find median")

        slow = self.head
        fast = slow
        
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        
        return slow.value


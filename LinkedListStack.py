from LinkedList import LinkedList

class LinkedListStack:

    def __init__(self):
        self.ll_stack = LinkedList()

    def push(self, new_data):
        # Time Complexity: O(1)
        # We add to the head (prepend) because it is efficient.
        self.ll_stack.prepend(new_data)

    def pop(self):
        # Time Complexity: O(1)
        # We remove from the head because we pushed to the head.
        return self.ll_stack.delete_from_head()

    def peek(self):
        # Time Complexity: O(1)
        # We look at the head node's data without removing it.
        if self.ll_stack.head is None:
            return None
        return self.ll_stack.head.data
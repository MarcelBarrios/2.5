from LinkedList import LinkedList

class LinkedListQueue:

    def __init__(self):
        self.ll_queue = LinkedList()

    def enqueue(self, new_data):
        # Time Complexity: O(1)
        # We add to the tail (append).
        self.ll_queue.append(new_data)

    def dequeue(self):
        # Time Complexity: O(1)
        # We remove from the head (the front of the line).
        return self.ll_queue.delete_from_head()

    def front(self):
        # Time Complexity: O(1)
        if self.ll_queue.head is None:
            return None
        return self.ll_queue.head.data
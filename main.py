from LinkedList import LinkedList
from LinkedListStack import LinkedListStack
from LinkedListQueue import LinkedListQueue

# --- Existing Linked List Tests (Commented out in your prompt) ---
'''ll = LinkedList()
ll.append("A")
ll.append("B")
ll.append("C")
ll.prepend("X")
ll.prepend("Z")
ll.delete_from_head()
ll.delete_from_head()
ll.delete_from_tail()
ll.print_list()'''

# --- TODO: test out stack ---
print("----------- TESTING STACK (LIFO) -----------")
my_stack = LinkedListStack()

print("Pushing: 10, 20, 30")
my_stack.push(10)
my_stack.push(20)
my_stack.push(30)

print(f"Peek top item (should be 30): {my_stack.peek()}")

print(f"Popping item (should be 30): {my_stack.pop()}")
print(f"Popping item (should be 20): {my_stack.pop()}")

print(f"Peek top item (should be 10): {my_stack.peek()}")


# --- TODO: test out queue ---
print("\n----------- TESTING QUEUE (FIFO) -----------")
my_queue = LinkedListQueue()

print("Enqueuing: Alice, Bob, Charlie")
my_queue.enqueue("Alice")
my_queue.enqueue("Bob")
my_queue.enqueue("Charlie")

print(f"Front of line (should be Alice): {my_queue.front()}")

print(f"Dequeuing (should be Alice): {my_queue.dequeue()}")
print(f"Dequeuing (should be Bob): {my_queue.dequeue()}")

print(f"Front of line (should be Charlie): {my_queue.front()}")

# Stack Implementation

class Stack:
    def __init__(self):
        self.stack = []

    # O(1) - Insert an element
    def push(self, item):
        self.stack.append(item)
        print(item, "pushed into stack")

    # O(1) - Remove the top element (average)
    def pop(self):
        if not self.stack:
            print("Stack is empty")
        else:
            print("Popped:", self.stack.pop())

    # O(1) - View the top element
    def peek(self):
        if not self.stack:
            print("Stack is empty")
        else:
            print("Top element:", self.stack[-1])

    # O(n) - Display all elements
    def display(self):
        print("Stack:", self.stack)


# Creating Stack object
s = Stack()

s.push(10)
s.push(20)
s.push(30)

s.display()
s.peek()
s.pop()
s.display()

# Queue Implementation

class Queue:
    def __init__(self):
        self.queue = []

    # O(1) - Insert an element
    def enqueue(self, item):
        self.queue.append(item)
        print(item, "added to queue")

    # O(n) - Remove the first element
    def dequeue(self):
        if not self.queue:
            print("Queue is empty")
        else:
            print("Removed:", self.queue.pop(0))

    # O(1) - View the first element
    def front(self):
        if not self.queue:
            print("Queue is empty")
        else:
            print("Front element:", self.queue[0])

    # O(n) - Display all elements
    def display(self):
        print("Queue:", self.queue)


# Creating Queue object
q = Queue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

q.display()
q.front()
q.dequeue()
q.display()

# Singly Linked List Implementation

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # O(1) - Insert at beginning
    def insert_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # O(n) - Insert at end
    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head

        while temp.next:
            temp = temp.next

        temp.next = new_node

    # O(n) - Delete an element
    def delete(self, data):
        temp = self.head

        if temp and temp.data == data:
            self.head = temp.next
            return

        while temp and temp.next:
            if temp.next.data == data:
                temp.next = temp.next.next
                return

            temp = temp.next

        print("Element not found")

    # O(n) - Search an element
    def search(self, data):
        temp = self.head

        while temp:
            if temp.data == data:
                print("Element found:", data)
                return

            temp = temp.next

        print("Element not found")

    # O(n) - Display elements
    def display(self):
        temp = self.head

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")


# Creating Linked List object
ll = LinkedList()

ll.insert_beginning(10)
ll.insert_end(20)
ll.insert_end(30)

ll.display()
ll.search(20)
ll.delete(20)
ll.display()

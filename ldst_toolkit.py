
class DynamicArray:
    def __init__(self, capacity=2):
        self._capacity = capacity
        self._size = 0
        self._data = [None] * self._capacity

    def _resize(self, new_capacity):
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
        self._data = new_data
        self._capacity = new_capacity
        print(f"  [RESIZE] capacity doubled → {self._capacity}")

    def append(self, x):
        if self._size == self._capacity:
            self._resize(self._capacity * 2)
        self._data[self._size] = x
        self._size += 1

    def pop(self):
        if self._size == 0:
            raise IndexError("pop from empty array")
        val = self._data[self._size - 1]
        self._data[self._size - 1] = None
        self._size -= 1
        return val

    def __str__(self):
        elements = [str(self._data[i]) for i in range(self._size)]
        return f"[{', '.join(elements)}]  (size={self._size}, capacity={self._capacity})"


# TASK 2A: Singly Linked List

class SNode:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, x):
        node = SNode(x)
        node.next = self.head
        self.head = node

    def insert_at_end(self, x):
        node = SNode(x)
        if not self.head:
            self.head = node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = node

    def delete_by_value(self, x):
        if not self.head:
            print(f"  [DELETE] List is empty. '{x}' not found.")
            return
        if self.head.data == x:
            self.head = self.head.next
            return
        curr = self.head
        while curr.next:
            if curr.next.data == x:
                curr.next = curr.next.next
                return
            curr = curr.next
        print(f"  [DELETE] Value '{x}' not found in list.")

    def traverse(self):
        elements = []
        curr = self.head
        while curr:
            elements.append(str(curr.data))
            curr = curr.next
        result = " -> ".join(elements) if elements else "EMPTY"
        print(f"  SLL: {result}")


# TASK 2B: Doubly Linked List

class DNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def insert_at_end(self, x):
        node = DNode(x)
        if not self.head:
            self.head = self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node

    def insert_after_node(self, target, x):
        curr = self.head
        while curr:
            if curr.data == target:
                node = DNode(x)
                node.next = curr.next
                node.prev = curr
                if curr.next:
                    curr.next.prev = node
                else:
                    self.tail = node
                curr.next = node
                return
            curr = curr.next
        print(f"  [INSERT_AFTER] Target '{target}' not found.")

    def delete_at_position(self, pos):
        # 0-based indexing
        if not self.head:
            print("  [DELETE_POS] List is empty.")
            return
        curr = self.head
        idx = 0
        while curr and idx < pos:
            curr = curr.next
            idx += 1
        if not curr:
            print(f"  [DELETE_POS] Position {pos} out of range.")
            return
        if curr.prev:
            curr.prev.next = curr.next
        else:
            self.head = curr.next
        if curr.next:
            curr.next.prev = curr.prev
        else:
            self.tail = curr.prev

    def traverse(self):
        elements = []
        curr = self.head
        while curr:
            elements.append(str(curr.data))
            curr = curr.next
        result = " <-> ".join(elements) if elements else "EMPTY"
        print(f"  DLL: {result}")


# TASK 3A: Stack using SinglyLinkedList

class Stack:
    def __init__(self):
        self._sll = SinglyLinkedList()
        self._size = 0

    def push(self, x):
        self._sll.insert_at_beginning(x)
        self._size += 1

    def pop(self):
        if self._size == 0:
            raise IndexError("Stack underflow: pop from empty stack")
        val = self._sll.head.data
        self._sll.head = self._sll.head.next
        self._size -= 1
        return val

    def peek(self):
        if self._size == 0:
            raise IndexError("Stack underflow: peek at empty stack")
        return self._sll.head.data

    def is_empty(self):
        return self._size == 0

    def __str__(self):
        elements = []
        curr = self._sll.head
        while curr:
            elements.append(str(curr.data))
            curr = curr.next
        return "TOP -> " + " -> ".join(elements) if elements else "Stack: EMPTY"


# TASK 3B: Queue using SinglyLinkedList

class Queue:
    def __init__(self):
        self._sll = SinglyLinkedList()
        self._tail = None
        self._size = 0

    def enqueue(self, x):
        node = SNode(x)
        if not self._sll.head:
            self._sll.head = node
            self._tail = node
        else:
            self._tail.next = node
            self._tail = node
        self._size += 1

    def dequeue(self):
        if self._size == 0:
            raise IndexError("Queue underflow: dequeue from empty queue")
        val = self._sll.head.data
        self._sll.head = self._sll.head.next
        if not self._sll.head:
            self._tail = None
        self._size -= 1
        return val

    def front(self):
        if self._size == 0:
            raise IndexError("Queue underflow: front of empty queue")
        return self._sll.head.data

    def is_empty(self):
        return self._size == 0

    def __str__(self):
        elements = []
        curr = self._sll.head
        while curr:
            elements.append(str(curr.data))
            curr = curr.next
        return "FRONT -> " + " -> ".join(elements) + " <- REAR" if elements else "Queue: EMPTY"


# TASK 4: Balanced Parentheses Checker using Stack

def is_balanced(expr):
    stack = Stack()
    matching = {')': '(', '}': '{', ']': '['}
    for ch in expr:
        if ch in '({[':
            stack.push(ch)
        elif ch in ')}]':
            if stack.is_empty() or stack.peek() != matching[ch]:
                return False
            stack.pop()
    return stack.is_empty()


# MAIN RUNNER - All Test Cases

def separator(title):
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)

if __name__ == "__main__":

    # TASK 1: Dynamic Array
    separator("TASK 1: Dynamic Array")

    da = DynamicArray(capacity=2)
    print("Appending 12 elements (initial capacity=2):")
    for i in range(1, 13):
        da.append(i * 10)
        print(f"  append({i * 10}) -> {da}")

    print("\nPopping 3 elements:")
    for _ in range(3):
        val = da.pop()
        print(f"  pop() returned {val} -> {da}")

    # TASK 2A: Singly Linked List
    separator("TASK 2A: Singly Linked List")

    sll = SinglyLinkedList()

    print("Insert 10, 20, 30 at end:")
    sll.insert_at_end(10); sll.insert_at_end(20); sll.insert_at_end(30)
    sll.traverse()

    print("Insert 5 at beginning:")
    sll.insert_at_beginning(5)
    sll.traverse()

    print("Insert 99 at beginning:")
    sll.insert_at_beginning(99)
    sll.traverse()

    print("Insert 100 at end:")
    sll.insert_at_end(100)
    sll.traverse()

    print("Delete by value 20:")
    sll.delete_by_value(20)
    sll.traverse()

    print("Delete by value 5:")
    sll.delete_by_value(5)
    sll.traverse()

    print("Delete value not in list (999):")
    sll.delete_by_value(999)
    sll.traverse()

    # TASK 2B: Doubly Linked List
    separator("TASK 2B: Doubly Linked List")

    dll = DoublyLinkedList()
    for v in [10, 20, 30, 40, 50]:
        dll.insert_at_end(v)
    print("Initial DLL:")
    dll.traverse()

    print("Insert 25 after node with value 20:")
    dll.insert_after_node(20, 25)
    dll.traverse()

    print("Insert 99 after node with value 50 (tail):")
    dll.insert_after_node(50, 99)
    dll.traverse()

    print("Delete at position 1 (0-based → removes second node):")
    dll.delete_at_position(1)
    dll.traverse()

    print("Delete at last position (index 5):")
    dll.delete_at_position(5)
    dll.traverse()

    # TASK 3A: Stack
    separator("TASK 3A: Stack (LIFO) using SLL")

    st = Stack()
    print("Push 10, 20, 30, 40:")
    for v in [10, 20, 30, 40]:
        st.push(v)
    print(f"  {st}")

    print(f"Peek: {st.peek()}")
    print(f"Pop: {st.pop()}")
    print(f"  {st}")
    print(f"Pop: {st.pop()}")
    print(f"  {st}")

    print("Underflow test (empty the stack then pop):")
    st.pop(); st.pop()
    try:
        st.pop()
    except IndexError as e:
        print(f"  Caught: {e}")

    # TASK 3B: Queue
    separator("TASK 3B: Queue (FIFO) using SLL")

    q = Queue()
    print("Enqueue 1, 2, 3, 4:")
    for v in [1, 2, 3, 4]:
        q.enqueue(v)
    print(f"  {q}")

    print(f"Front: {q.front()}")
    print(f"Dequeue: {q.dequeue()}")
    print(f"  {q}")
    print(f"Dequeue: {q.dequeue()}")
    print(f"  {q}")

    print("Underflow test (empty the queue then dequeue):")
    q.dequeue(); q.dequeue()
    try:
        q.dequeue()
    except IndexError as e:
        print(f"  Caught: {e}")

    # TASK 4: Balanced Parentheses Checker
    separator("TASK 4: Balanced Parentheses Checker")

    test_cases = [
        ("([])",   True),
        ("([)]",   False),
        ("(((", False),
        ("",       True),
        ("{[()]}",  True),
        ("((()))",  True),
        ("{(})",    False),
        ("[]{}()",  True),
    ]

    print(f"  {'Expression':<15} {'Expected':<12} {'Got':<12} {'Pass/Fail'}")
    print(f"  {'-'*15} {'-'*10} {'-'*10} {'-'*9}")
    all_pass = True
    for expr, expected in test_cases:
        result = is_balanced(expr)
        status = "PASS" if result == expected else "FAIL"
        if status == "FAIL":
            all_pass = False
        display = f'"{expr}"' if expr else '""'
        print(f"  {display:<15} {str(expected):<12} {str(result):<12} {status}")

    print(f"\n  Overall: {'ALL TESTS PASSED ✓' if all_pass else 'SOME TESTS FAILED ✗'}")

    print("\n" + "=" * 60)
    print("  END OF LDST TOOLKIT OUTPUT")
    print("=" * 60)

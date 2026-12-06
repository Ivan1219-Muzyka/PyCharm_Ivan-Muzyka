def prepend(self, value):
    node = Node(value)
    node.next = self.head
    self.head = node
    if self.tail is None:
        self.tail = node
    self._length += 1

def pop_first(self):
    if self.head is None:
        raise IndexError("Список порожній")
    value = self.head.value
    self.head = self.head.next
    self._length -= 1
    if self.head is None:
        self.tail = None
    return value

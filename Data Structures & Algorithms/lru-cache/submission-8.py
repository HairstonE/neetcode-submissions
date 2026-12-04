class Node: 
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.d = dict()
        self.head = None
        self.tail = None 
        self.len = 0

    def move_to_tail(self, node):
        if node is self.tail:
            return
        if node is self.head:
            self.head = self.head.prev
        node.prev.next = node.next
        if node.next:
            node.next.prev = node.prev
        
        self.tail.prev = node
        node.next = self.tail
        node.prev = None
        self.tail = node

    def get(self, key: int) -> int:
        if key not in self.d: return -1

        node = self.d.get(key)
        self.move_to_tail(node)
        return node.val
        
    def put(self, key: int, value: int) -> None:
        if key in self.d:
            node = self.d[key]
            node.val = value
            self.move_to_tail(node)
            return

        node = self.d[key] = Node(key, value)
        if self.len == 0:
            self.head = self.tail = node
        else:
            self.tail.prev = node
            node.next = self.tail
            self.tail = node
        self.len += 1

        if self.len > self.cap:
            to_del = self.head.key
            self.head = self.head.prev
            self.head.next = None
            del self.d[to_del]
            self.len -= 1



        

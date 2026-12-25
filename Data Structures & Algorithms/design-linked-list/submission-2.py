class MyLinkedList:

    def __init__(self):
        dummy_node = Node(-1)
        self.head = dummy_node
        self.tail = dummy_node

    def get(self, index: int) -> int:
        cur = self.head.next
        if not cur:
            return -1
        i = 0
        while i < index:
            i += 1
            cur = cur.next
            if not cur:
                return -1
        return cur.val

    def addAtHead(self, val: int) -> None:
        new_node = Node(val)
        new_node.next = self.head.next
        self.head.next = new_node
        if not new_node.next:
            self.tail = new_node

    def addAtTail(self, val: int) -> None:
        new_node = Node(val)
        self.tail.next = new_node
        self.tail = new_node

    def addAtIndex(self, index: int, val: int) -> None:
        cur = self.head
        if not cur:
            return
        i = 0
        while i < index:
            i += 1
            cur = cur.next
            if not cur:
                return
        new_node = Node(val)
        new_node.next = cur.next
        cur.next = new_node
        if not new_node.next:
            self.tail = new_node

    def deleteAtIndex(self, index: int) -> None:
        cur = self.head
        if not cur:
            return
        i = 0
        while i < index:
            i += 1
            cur = cur.next
            if not cur:
                return
        if not cur.next:
            return
        cur.next = cur.next.next
        if not cur.next:
            self.tail = cur


class Node:

    def __init__(self, val, next=None):
        self.val = val
        self.next = next

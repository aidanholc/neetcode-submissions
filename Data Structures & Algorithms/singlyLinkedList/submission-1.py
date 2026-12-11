class LinkedList:
    class Node:
        def __init__(self, val, next = None):
            self.val = val
            self.next = next

    def __init__(self):
        self.length = 0
        self.head = None
        self.tail = None
    
    def get(self, index: int) -> int:
        if index >= self.length or index < 0:
            return -1
        
        cur_node = self.head
        for i in range(index):
            cur_node = cur_node.next
        return cur_node.val

    def insertHead(self, val: int) -> None:
        if self.length == 0:
            self.head = self.Node(val)
            self.tail = self.head
        else:
            new_head = self.Node(val, self.head)
            self.head = new_head
        self.length += 1
        

    def insertTail(self, val: int) -> None:
        if self.length == 0:
            self.head = self.Node(val)
            self.tail = self.head
        else:
            self.tail.next = self.Node(val)
            self.tail = self.tail.next
        self.length += 1


    def remove(self, index: int) -> bool:
        if index >= self.length or index < 0:
            return False

        parent = None
        cur_node = self.head
        for i in range(index):
            parent = cur_node
            cur_node = cur_node.next

        # Update head
        if index == 0: 
            self.head = cur_node.next
        else:
            parent.next = cur_node.next      

        if index == self.length - 1: # Update tail
            self.tail = parent

        self.length -= 1
        return True

    def getValues(self) -> List[int]:
        backing_arr = list()
        cur_node = self.head
        while cur_node:
            backing_arr.append(cur_node.val)
            cur_node = cur_node.next
        return backing_arr
        

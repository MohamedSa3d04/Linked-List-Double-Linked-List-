# Double Linked List enables us to go forward and backward in the list
# Which give us the ability to travers dinamically in the list

class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

        # Move BackWard
        self.prev = None
    
class Double_Linked_List:
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0


    # A generic function to linke node1 with node2
    @staticmethod
    def _link(node1, node2):
        node1.next = node2
        node2.prev = node1

    def insert_end(self, value):
        node = Node(value)

        # Case1: Empty list
        if not self.head:
            self.head = self.tail = node
            return
        
        # More than one element
        self._link(self.tail, node)
        self.tail = node 
        self.length += 1


    def insert_front(self, value):
        node = Node(value)

        # Case1: Empty List
        if not self.head:
            self.head = self.tail = node
            return
        
        self._link(node, self.head)
        self.head = node
        self.length += 1


    def insert_mid(self, first, second, mid):
        self._link(first, mid)
        self._link(mid, second)
        self.length += 1

    def insert_sorted(self, value):
        node = Node(value)
        

        # Case1: Empty List Or Smaller Than Head
        if not self.head or value <= self.head.val:
            self.insert_front(value)
            return
        
        # Case2: Value bigger than tail
        if value >= self.tail.val:
            self.insert_end(value)
            return
        # Case3: Multi-Nodes
        prev, cur = None, self.head
        while cur:
            if value <= cur.val:
                self.insert_mid(prev, cur, mid=node)
                return
            prev = cur
            cur = cur.next

    
    def delete_front(self):
        if self.head:

            # one node
            if self.head == self.tail:
                self.head = self.tail = None
                return
            
            # Multi
            temp = self.head.next
            self.head = temp
            temp.prev = None
        
    def delete_end(self):
        if self.head:

            # one node
            if self.head == self.tail:
                self.head = self.tail = None
                return
            
            # Mulit
            prev = self.tail.prev
            self.tail = prev
            prev.next = None

    # Utility to delete a specific node 
    def _delete_and_link(self, node):
        if node == self.head:
            self.delete_front()
            prev = self.head

        elif node == self.tail:
            prev = self.tail.prev
            self.delete_end()
            

        else:
            prev = node.prev
            self._link(prev, node.next)
        
        return prev

    
    def delete_value(self, value):
        assert self.length > 0 , "Empty List!"

        cur = self.head
        while cur:
            if cur.val == value:
                self._delete_and_link(cur)
                self.length -= 1
                return
            cur = cur.next
        
        raise Exception("Value Not Exist!")




    def __len__(self):
        return self.length
    

    def __str__(self, forward=True):
        output_str = ""

        if forward:
            cur = self.head 
        else:
            cur = self.tail

        while cur:
            output_str += f"{cur.val} <_> " 
            if cur:
                cur = cur.next
            else:
                cur = cur.prev
    
        

        return output_str.strip(' <_> ')

dll = Double_Linked_List()
dll.insert_sorted(3)
dll.insert_sorted(13)
dll.insert_sorted(-3)
dll.insert_sorted(33)
dll.insert_sorted(-122)
print(dll)
dll.delete_value(3)
print(dll)

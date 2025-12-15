class Node:
    def __init__(self, value):
        self.val = value
        self.next = None
    
class Linked_List:
    def __init__(self):
        self.head = None

    def append(self, value): # O(N)
        node = Node(value)
        if self.head:
            cur = self.head
            while cur.next: # Move to the end node O(N)
                cur = cur.next

            cur.next = node
            


        else:
            self.head = node
    
    def insert(self, index, value): # O(N)
        node = Node(value)
        if self.head:
            cur = self.head

            # Handling Spcial Case:
            if index == 0:
                node.next = cur
                self.head = node
                return

            # Normal Case
            cur_index = 0
            prev = None
            while cur and cur_index < index-1:
                prev = cur
                cur = cur.next
                cur_index += 1

            if cur:
                temp = cur.next
                cur.next = node
                node.next = temp
            
            else:
                prev.next = node
                print("Index Out Of Range, Node Appended")

        else:
            self.head = node

    def index(self, value):
        if self.head:
            cur = self.head
            pos = -1

            while cur:
                pos += 1
                if cur.val == value:
                    break
                
                cur = cur.next

            if not cur:
                return -1
            return pos
           
        else:
            raise Exception("Linked List Is Empty")
        
    

    # Remove element with index
    def remove(self, index):
        assert index >= 0 and index < len(self), "Index. Out Of Range"

        # Special Case
        if index == 0:
            self.head = self.head.next
            return


        cur = self.head
        cur_index = 0
        prev = None
        while cur:
            if cur_index == index:
                prev.next = cur.next
            prev = cur
            cur = cur.next
            cur_index += 1

    def remove_value(self, value):
        index = self.index(value)
        assert index != -1, "Value not exist"

        self.remove(index)

    # Problem1: Try to insert sorted elements
    def insert_sorted(self, value):
        node = Node(value)
        if self.head:
            cur = self.head

            # Special Case2: One Element
            if not cur.next:
                if cur.val >= value:
                    self.insert(0, value)
                else:
                    self.insert(1, value)

                return
            

            prev = cur
            cur = cur.next

            # Special Case2: Smaller than the head
            if value <= prev.val:
                node.next = self.head
                self.head = node

                return 
            
            while prev and cur.val < value:
                prev = cur
                cur = cur.next
                if not cur.next: # check the existance of the next move
                    self.append(value)
                    return
            
            prev.next = node
            node.next = cur
            
            

            




         

            
        else: #Special Case1: No elements
            self.head = node


    def __len__(self):
        length = 0
        cur = self.head
        while cur:
            length += 1
            cur = cur.next
        
        return length
    def __str__(self):
        output_string = ""
        cur = self.head
        while cur:
            output_string += f'{cur.val} -> '
            cur = cur.next
        
        return output_string.strip(' -> ')

linked_list = Linked_List()
linked_list.insert_sorted(3)
linked_list.insert_sorted(5)
linked_list.insert_sorted(2)
linked_list.insert_sorted(-1)
linked_list.insert_sorted(-211)
linked_list.insert_sorted(3241)
linked_list.insert_sorted(2111111)
print(linked_list, len(linked_list))
# linked_list.remove_value(232)
# print(linked_list, len(linked_list))

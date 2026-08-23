print('Name:Md.Mahfuzur Rahman\n ID:25203090')
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class SinglyLinkedList:
    def __init__(self):
        self.head = None
    def insert_position(self, data, position):
        new_node = Node(data)
        if position == 0:
            new_node.next = self.head
            self.head = new_node
            return
        temp = self.head
        count = 0
        while temp and count < position - 1:
            temp = temp.next
            count += 1
        if temp is None:
            print("Invalid Position")
            return
        new_node.next = temp.next
        temp.next = new_node
    def traverse(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")
ll = SinglyLinkedList()
ll.insert_position(10, 0)
ll.insert_position(20, 1)
ll.insert_position(30, 2)
print('Before Insert:')
ll.traverse()
ll.insert_position(25, 2)
print('After Insert:')
ll.traverse()
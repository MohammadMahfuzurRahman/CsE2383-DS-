print('Name:Md.Mahfuzur Rahman\n ID:25203090')
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class SinglyLinkedList:
    def __init__(self):
        self.head = None
    def insert_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node
    def count_total(self):
        count = 0
        temp = self.head
        while temp:
            count += 1
            temp = temp.next
        return count
    def count_even(self):
        count = 0
        temp = self.head
        while temp:
            if temp.data % 2 == 0:
                count += 1
            temp = temp.next
        return count
    def count_odd(self):
        count = 0
        temp = self.head
        while temp:
            if temp.data % 2 != 0:
                count += 1
            temp = temp.next
        return count
    def traverse(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")
ll = SinglyLinkedList()
ll.insert_end(10)
ll.insert_end(15)
ll.insert_end(20)
ll.insert_end(25)
ll.insert_end(30)
ll.traverse()
print("Total Nodes =", ll.count_total())
print("Even Nodes =", ll.count_even())
print("Odd Nodes =", ll.count_odd())
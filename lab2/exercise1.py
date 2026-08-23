print('Name:Md.Mahfuzur Rahman\n ID:25203090')
class Queue:
    def __init__(self):
        self.items = []
    def enqueue(self, item):
        self.items.append(item)
    def dequeue(self):
        self.items.pop(0)
    def front(self):
        print('Front Items In List:',self.items[0])
    def rear(self):
        print('Rear Items In List:',self.items[-1])
    def isEmpty(self):
        if len(self.items)==0:
            print('Empty List')
        else:
            print('Not Empty List')
    def display(self):
        print('Queue List Is:',self.items)
obj=Queue()
print('Before Add Any Items In List')
obj.isEmpty()
obj.enqueue(8)
obj.enqueue(10)
obj.enqueue(74)
obj.enqueue(61)
obj.enqueue(45)
print('After Add  Items In List')
obj.isEmpty()
obj.display()
obj.dequeue()
print('After Dequeue an  Items In List')
obj.display()
obj.front()
obj.rear()
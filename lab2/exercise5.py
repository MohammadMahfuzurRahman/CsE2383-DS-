print('Name:Md.Mahfuzur Rahman\n ID:25203090')
class Queue:
    def __init__(self):
        self.items = []
    def enqueue(self, data):
        self.items.append(data)
    def dequeue(self):
        if len(self.items) == 0:
            print("Queue is Empty")
        else:
            return self.items.pop(0)
n = [5, 10, 15, 20, 25]
q = Queue()
for i in n:
    q.enqueue(i)
while len(q.items) > 0:
    print(q.dequeue(), end=" ")
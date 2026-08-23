print('Name:Md.Mahfuzur Rahman\n ID:25203090')
class Queue:
    def __init__(self):
        self.queue = []
    def enqueue(self, data):
        if len(self.queue) >= 5:
            print("Overflow")
        else:
            self.queue.append(data)
    def dequeue(self):
        if len(self.queue) == 0:
            print("Underflow")
        else:
            print("Deleted:", self.queue.pop(0))
    def display(self):
        if len(self.queue) == 0:
            print("Queue is Empty")
        else:
            print("Queue:", self.queue)
q = Queue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.enqueue(40)
q.enqueue(50)
q.display()
q.enqueue(60)    # Overflow
q.dequeue()
q.dequeue()
q.display()
q.enqueue(60)
q.enqueue(70)
q.display()
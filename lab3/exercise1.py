print('Name:Md.Mahfuzur Rahman\n ID:25203090')
class stackList:
    def __init__(self):
        self.items=[]
    def push(self,data):
        self.items.append(data)
    def peek(self):
        print('Items In List At Index 2 is:',self.items[2])
    def isEmpty(self):
        if len(self.items)==0:
            print('Stack List Empty')
        else:
            print('Stack List Not Empty')
    def display(self):
        print('Stack List:',self.items)
n = [5, 10, 15, 20, 25]
obj=stackList()
obj.isEmpty()
for i in n:
    obj.push(i)
obj.isEmpty()
print('Before Pop List Is:')
obj.display()
obj.items.pop(-1)
obj.peek()
print('After Pop List Is:')
obj.display()

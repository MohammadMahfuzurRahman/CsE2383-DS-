print('Name:Md.Mahfuzur Rahman\n ID:25203090')
class Stack:
    def __init__(self):
        self.items= []
    def push(self, data):
        self.items.append(data)
    def pop(self):
        if len(self.items) == 0:
            return None
        return self.items.pop()
    def isEmpty(self):
        return len(self.items) == 0
num=int(input("Enter a decimal number: "))
s = Stack()
if num == 0:
    print("Binary = 0")
else:
    while num > 0:
        s.push(num % 2)
        num = num // 2
    print("Binary =", end=" ")
    while not s.isEmpty():
        print(s.pop(), end="")
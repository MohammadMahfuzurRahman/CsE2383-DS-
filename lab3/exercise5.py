print('Name:Md.Mahfuzur Rahman\n ID:25203090')
class Stack:
    def __init__(self):
        self.items = []
    def push(self, data):
        self.items.append(data)
    def pop(self):
        if len(self.items) == 0:
            return None
        return self.items.pop()
    def isEmpty(self):
        return len(self.items) == 0
text = input("Enter a string: ")
s = Stack()
for ch in text:
    s.push(ch)
print("Reversed String =", end=" ")
while not s.isEmpty():
    print(s.pop(), end="")
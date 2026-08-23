class stack:
    def __init__(self):
        self.s = []
    def push(self, data):
        self.s.append(data)
    def pop(self):
        return self.s.pop() if self.s else None
    def top(self):
        return self.s[-1] if self.s else None
    def is_empty(self):
        return len(self.s) == 0
    def display(self):
        print('output:', self.s)
def presdiancecheck(b):
    if b == "^":
        return 3
    if b == "*" or b == "/":
        return 2
    elif b == "+" or b == "-":
        return 1
    else:
        return 0
def infix_to_postfix(n):
    b = ""
    obj = stack()
    for i in n:
        if i.isalnum():
            b += i
        elif i in "([{":
            obj.push(i)
        elif i in "+-*/^":
            while not obj.is_empty() and obj.top() not in "([{" and presdiancecheck(obj.top()) >= presdiancecheck(i):
                b += obj.pop()
            obj.push(i)
        elif i in ")]}":
            while not obj.is_empty() and obj.top() not in "([{" :
                b += obj.pop()
            if not obj.is_empty():
                obj.pop()
    while not obj.is_empty():
        b += obj.pop()
    print(b)
    return b
infix_to_postfix('{a+b{d*c}}')
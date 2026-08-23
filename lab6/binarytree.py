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
        elif i == '+' or i == '-' or i == '*' or i == '/' or i == '^':
            while not obj.is_empty():
                top_char = obj.top()
                if top_char =='('or top_char =='['or top_char=='{':
                    break
                top_precedence = presdiancecheck(top_char)
                current_precedence = presdiancecheck(i)
                if top_precedence >= current_precedence:
                    b += obj.pop()
                else:
                    break
            obj.push(i)
        elif i == ')' or i == ']' or i == '}':
            while not obj.is_empty():
                top_char = obj.top()
                if top_char == '(' or top_char == '[' or top_char == '{':
                    break
                b += obj.pop()
            if not obj.is_empty():
                obj.pop()
    while not obj.is_empty():
        b += obj.pop()
    print("Infix To Postfix:",b)
    print("Infix To Prefix:",b[::-1])
infix_to_postfix('{a+b{d*c}}')

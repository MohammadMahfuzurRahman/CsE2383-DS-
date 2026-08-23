print('Name:Md.Mahfuzur Rahman\n ID:25203090')
class stacklist:
    def __init__(self):
        self.items=[]
        self.items2=[]
    def push(self,i):
        self.items.append(i)
    def push1(self,i):
        self.items2.append(i)
    def isempty(self):
        if len(self.items)==0:
            print('Empty')
        else:
            print('not empty')
    def show(self):
        print(self.items2)
def eval(exp):
    b=stacklist()
    q=int(0)
    for i in exp:
        if i=='('or i=='['or i=='{':
            b.push(i)
        elif i==')'or i==']'or i=='}':
            b.push1(i)
        
    for c in range(len(b.items)-1, -1, -1):
        if len(b.items2) == 0:
            break
        
        if b.items[c]=='('and b.items2[q]==')':
            b.items.pop()
            b.items2.pop(q)
            
        elif b.items[c]=='{'and b.items2[q]=='}':
            b.items.pop()
            b.items2.pop(q)
            
        elif b.items[c]=='['and b.items2[q]==']':
            b.items.pop()
            b.items2.pop(q)
    if len(b.items) == 0 and len(b.items2) == 0:
        print("Balanced")
    else:
        print("NOT Balanced")
eval("(a+b)*(c+d)")
eval("(a+b*(c-d)")
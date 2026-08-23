print("Name:Md.Mahfuzur Rahman\nID:25203090")
my_list=[10,20,50,24,69,12,45,23,7,9]
print('Initial List:',my_list)
my_list.append(33)
print('After Insert An Element:',my_list)
my_list.remove(24)
print('After Delete 24 :',my_list)
if 69 in my_list:
    print('Element Found')
else:
    print('Element Not Found')
print('Maximum Value:',max(my_list))
print('Minimum Value:',min(my_list))
print("Reverse List:",my_list[::-1])
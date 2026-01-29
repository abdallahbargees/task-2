li=[]
no=int(input('how many numbers you want in list:'))
for i in range(no):
    add=int(input('enter number:'))
    li.append(add)
for j in li:
    if j%3==0:
        print(f'{j} is divisible by 3')
    else:
        print(f'{j} is not divisible by 3')
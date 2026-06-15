                                                                                                                                                                                                                                   
'''a=10
b=20
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)

a=100
b=200
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)

a=1000
b=2000
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)'''
#functions

'''def calculate(a,b):
   print("the sum is",a+b)
   print("the diff is",a-b)
   print("the product is",a*b)
calculate(10,20)
calculate(100,200)
calculate(1000,2000)'''

'''def calculate(a,b):
   print("the intdiv is",a/b)
   print("the power is",a//b)
   print("the modules is",a%b)
calculate(10,20)
calculate(100,200)
calculate(1000,2000)'''

'''def add(a,b):
    print(a+b)
add(5,6)'''

'''while True:
    def add():
        a=int(input())
        b=int(input())
        print(a+b)
    add()'''

'''def add():
 a=int(input("a value"))
 b=int(input("b value"))
 print(a+b)
 add()
add()'''

'''def fullname():
 fname=int(input("first name"))
 lname=int(input("last name"))
 print((fname+" "+lname).title())
fullname()'''

'''def value():
    a =int(input("a value"))
    b =int(input("b avlue"))
    option=int(input("choose the option 1.add 2.sub 3.mul"))
    print(a+b)
    print(a+b)
    print(a+b)   
value()'''

'''def split_bill():
    total_persons=int(input("enter a no of person"))
    amount=int(input("enter amount"))
    perhead=amount//total_persons
    print("amounr per head is",perhead)
split_bill()'''

'''def split_bill():
    a =int(input("total_person"))
    b =int(input("amount"))
    print(f"perhead {b//a}")
split_bill()'''

'''def split_bill():
    a =int(input("total_person"))
    b =int(input("amount"))
    print("perhead {}".format(b//a))
split_bill()'''

while True:
        def add():
                print(a+b)
        def sub():
                print(a-b)
        def mul():
                print(a*b)
        a=int(input("a value"))
        b=int(input("b value"))
        option=int(input('''choose the option
                                 1.add
                                 2.sub
                                 3.mul'''))
        if option==1:
                add()
        elif option==2:
                sub()
        elif option==3:
                mul()

#print-print just shows the human user input in a console
#return-return will terminate the function and give backs a value from the function 

'''a=10
b=20
print("the sum is",a+b)
print("the diff is",a-b)
print("the product",a*b)
a=100
b=200
print("the sum is",a+b)
print("the diff is",a-b)
print("the product",a*b)
a=1000
b=2000
print("the sum is",a+b)
print("the diff is",a-b)
print("the product",a*b)'''

#function
'''def calculate(a,b):
    print("the sum is",a+b)
    print("the diff is",a-b)
    print("the product",a*b)
calculate(10,20)
calculate(100,200)
calculate(1000,2000)'''

'''def calculate(a,b):
    print("the division",a//b)
    print("the module is",a%b)
    print("the power",a**b)
calculate(10,20)
calculate(2,6)
calculate(4,5)'''
#run-time input

'''def add():
    a=int(input("enter the a value"))
    b=int(input("enter the b value"))
    print(a+b)
add()'''

'''while True:
    def fullname():
        fname=input("first name")
        lname=input("last name")
        print((fname+" "+lname).title())
    fullname()'''

#print v/s return
'''def mul(a,b):
    print(a*b)
mul(4,5)'''

'''def mul(a,b):
    return a*b
print(mul(6,3))'''

'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    print(c)
    print(d)
    print(e)
cal(2,4)'''

'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    #return c
    #return d
    #return e
    return c,d,e
print(cal(3,5))'''


'''def splitbill():
    a=int(input("enter the total no.of friends"))
    b=int(input("enter the amount"))
    print("per head bill is",b//a)
splitbill()'''

    
'''def splitbill():
    a=int(input("enter the total no.of friends"))
    b=int(input("enter the amount"))
    c=b//a
    print("bill is {}".format (c))
    print(f"bill is {c}")
splitbill()'''

'''def splitbill():
    a=int(input("enter the total no.of friends"))
    b=int(input("enter the amount"))
    print("bill is {}".format(b//a))
    print(f"bill is {b//a}")
splitbill()'''


#task
students=int(input("enter the no.of students"))
mark=[]
for i in range(students):
    marks=int(input("enter the student marks"))
    mark.append(marks)
for j in mark:
    print(j)
heighest_marks=max(mark)
lowest_marks=min(mark)
total_marks=sum(mark)
average_marks=total_marks//students

print("Marks Analysis Report......")
print("............................")
print("heighest marks",heighest_marks)
print("lowest marks",lowest_marks)
print("total marks",total_marks)
print("average marks",average_marks)
    

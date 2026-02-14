#control flow stmt
#If stmt
if 5<10:
    print("10 is greater than 5")
    print("program Ended")
#if-else stmt
if 5>10:
    print("10 is greater than 5")
else:
    print("5 is less")
#if-elif-else stmt
l1="S"
if l1=="B":
    print("B")
elif l1=="C":
    print("C")
elif l1=="A":
    print("A")
else:
    print("letter not found")

#LOOPING STMT

#While loop
count=0
while(count<3):
    count=count+1
    print("\nHello Python")

count=0
while(count<0):
    count=count+1
    print("\nHello Python")
print("out of block")
#while with list
a=[1,2,3,4,5]
while a:
    print(a.pop())

count=0
while(count<3):count=count+1;print("\nHello Python")

#for loop 
s=['python',3,'night',9.7,'excellent']
for i in s:
    print(i)

#range function
for i in range(9):
    print(i,end="")
print()

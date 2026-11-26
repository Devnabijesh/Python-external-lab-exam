numbers=[10,20,30,40,50]
print("Original list:",numbers)
x=int(input("Enter a number to search:"))
if x in numbers:
    print("Number found")
else:
    print("Number not found")
numbers[0]=100
print("After update:",numbers)
numbers.append(60)
print("After append:",numbers)
numbers.remove(30)
print("After remove:",numbers)
numbers.sort()
print("After sorting:",numbers)
numbers.reverse()
print("After reverse:",numbers)
Even_numbers=[n for n in numbers if n%2==0]
print("Even numbers:",Even_numbers)


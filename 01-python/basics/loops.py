number = [1,-2,3,-4,5,6,-7,-8,9,10]

posCount = 0

for num in number:
    if num>0:
        posCount+=1
print("Count of positive number", posCount) 
print()
# sum of even numbers up to n   

print("sum of even numbers up to n")

n=10
sum_even=0
for num in range(1,n+1):
    if num%2==0:
        sum_even+=num
print(sum_even)
print()

# multiplication of table skip 5th
print("multiplication of table skip 5th")
num = 3
for i in range(1,11):
    if i==5:
        continue
    print(num, "X",i,"=",num * i)   
    
print()    
# reverse string using looop
print("reverse string using looop")

intput_str="Python"
reversed_str = ""

for char in intput_str:
    reversed_str = char + reversed_str
print(reversed_str)    
print()

# Check single letter in string

print("Check single letter in string")

input_str2 = "teeter"

for char in input_str2:
    if input_str2.count(char) == 1:
        print(char, "This letter ocurs onces")
        break
print()    
# factorial

print("factorial")

number = 5
fact = 1

while(number>0):
    fact = fact * number
    number -= 1
print(f"Factorial of {number}!: is",fact)

#validate input
while True:
    number = int(input("Enter value b/w 1 and 10: "))
    
    if 1<= number <=10:
        print("Thnaks")
        break
    else:
        print("Invalid number try again")
        
# prime number checker

nnm = int(input("Enter an number: "))
isPrime = True

if nnm > 1:
    for i in range(2,nnm):
        if( nnm % i) == 0  :
            isPrime = False
            break      
print(isPrime)  

#list uniqueness checker

items = ["apple","banana","oranges","apple","mango"]

unique_item = set()

for item in items:
    if item in unique_item:
        print("Duplicate: ",item)
        break
    unique_item.add(item)
      
    
num =int(input("Enter a number: "))

if num % 2 == 0:
         print(f" {num} is an even number.")
else:
    print(f" {num} is an odd number.")

num2 =int(input("Enter a number: "))
if num2 % 2 == 0:
         print(f" {num2} is an even number.")
else:
    print(f" {num2} is an odd number.")

sum = 0
for i in range(1, 51):
    sum += i
print("The sum of the numbers 1 to 50 is:", sum)


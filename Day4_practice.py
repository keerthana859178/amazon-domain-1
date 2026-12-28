print("DAY 4 - CONDITIONALS AND LOOPS")

n = int(input("Enter a number: "))

if n % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

print("Numbers from 1 to", n)

for i in range(1, n + 1):
    print(i)
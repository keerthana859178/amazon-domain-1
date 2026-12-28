print("AMAZON ML SUMMER SCHOOL 2026")
print("DAY 1 - BASELINE ASSESSMENT")

name = input("Enter your name: ")

print("\nHello", name)
print("Let's check your Python basics.")

score = 0

print("\n1. Which language is used for Machine Learning?")
print("A. HTML")
print("B. Python")
print("C. CSS")
print("D. SQL")

ans = input("Enter your answer: ").upper()

if ans == "B":
    print("Correct!")
    score += 1
else:
    print("Incorrect! Correct answer is B. Python")

print("\n2. Which data type stores whole numbers?")
print("A. int")
print("B. str")
print("C. list")
print("D. bool")

ans = input("Enter your answer: ").upper()

if ans == "A":
    print("Correct!")
    score += 1
else:
    print("Incorrect! Correct answer is A. int")

print("\n3. Which symbol is used for equality comparison?")
print("A. =")
print("B. ==")
print("C. !")
print("D. +")

ans = input("Enter your answer: ").upper()

if ans == "B":
    print("Correct!")
    score += 1
else:
    print("Incorrect! Correct answer is B. ==")

print("\nYour Baseline Score:", score, "/3")

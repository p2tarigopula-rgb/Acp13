print("=====Star Pyramid Pattern=====")

rows = int(input("Enter the amount of rows you want: "))

for i in range(rows):
    for j in range(i+1):
        print("* ", end="")
    print()

print("=====Floyd's Triangle=====")
rows = int(input("Enter the amount of rows you want: "))
number = 1

for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(number, end=" ")
        number += 1
    print()

print("=====Diamond Number Pattern=====")

rowSize = int(input("Enter the amount of rows: "))
if rowSize%2==0:
    halfDiamRow = int(rowSize/2)
else:
    halfDiamRow = int(rowSize/2)+1
space = halfDiamRow- 1

for i in range(1, halfDiamRow+1):
    for j in range(1, space+1):
        print(end=" ")
    space = space-1
    num = 1
    for j in range(2*i-1):
        print(end=str(num))
        num = num+1
    print()
space = 1
for i in range(1, halfDiamRow):
    for j in range(1, space+1):
        print(end=" ")
    space = space+1
    num = 1
    for j in range(1, 2*(halfDiamRow-i)):
        print(end=str(num))
        num = num+1
    print()


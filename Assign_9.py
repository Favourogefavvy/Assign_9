#Write the code to print the first n series of a fibonacci sequence
n = int(input("Enter a number term: "))
a, b = 0, 1
print("fibonacci sequence:")
for i in range(n):
    print(a, end =" ")
    a, b = b, a + b
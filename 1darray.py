import numpy as np

n = int(input("Enter size of array: "))

arr = []

for i in range(n):
    x = int(input("Enter element: "))
    arr.append(x)

a = np.array(arr)

print("1D Array:")
print(a)
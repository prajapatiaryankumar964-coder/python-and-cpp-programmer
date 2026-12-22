import numpy as np

dimensions = []
for i in range(4):
    size = int(input(f"Enter size of dimension {i + 1}: "))
    dimensions.append(size)

arr = []
for i in range(np.prod(dimensions)):
    x = int(input("Enter element: "))
    arr.append(x)

a = np.array(arr).reshape(dimensions)

print("4D Array:")
print(a)
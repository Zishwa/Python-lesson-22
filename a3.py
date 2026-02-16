import array as arr
array1 = arr.array('i', [1, 2, 3, 4, 5, 2, 3, 4, 5, 6])
print("Array 1:", array1)
print("Number of occurrences of 2 in array1:", array1.count(2))

array1.reverse()
print("Reversed array1:", array1)
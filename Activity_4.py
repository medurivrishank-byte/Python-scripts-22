import array as arr
a=arr.array('i',[1,2,3,4])
print("The elements of array a are:")
for i in range(4):
    print(a[i])
print()
b=arr.array('d',[1.2,3.4,8.2,3.5])
print("The elements of array b are:")
for i in range(4):
    print(b[i])
print()
a.insert(1,4)
print("The elements of array a after insertion are:")
for i in a:
    print(i)
print()
b.append(3.4)
print("The elements of array a after appending are:")
for i in b:
    print(i)
print()
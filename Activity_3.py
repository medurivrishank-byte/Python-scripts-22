import array as arr
array_num=arr.array('i',[1,3,5,4,6,2,3,5,3])
print("Original array:",str(array_num))
print("Number of occurances of the number 3:",str(array_num.count(3)))
array_num.reverse()
print(str(array_num))
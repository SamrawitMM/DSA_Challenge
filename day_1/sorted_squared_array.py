def square_array(array):
    sqr_array = [ i*i  for i in array]
    return sqr_array

arr = [1, 2, 3, 4]
print(square_array(arr))
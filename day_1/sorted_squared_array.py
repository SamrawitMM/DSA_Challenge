def square_array(array):
    sqr_array = [ i*i  for i in array]
    return sqr_array

arr = [1, 2, 3, 4]
print(square_array(arr))


def monotone(array):

    monotonicity = all( array[i] >= array[i+1] for i in range(len(array)-1)) or \
                    all(array[i] <= array[i+1] for i in range(len(array) -1 ))
    return monotonicity

print(monotone(arr))
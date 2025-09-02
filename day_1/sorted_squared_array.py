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



#  The input array elements even though sorted might consist of negative values which
#  will not return the result correctly in the above
#  Therefore we will be uring the two-pointer method to optimize the code and the brute force
#  method implmentation also can be shown as below


#### Mthod 1 -> Brute force ####

def square_array2(array):
    n = len(array)
    res   = [0] * n

    for i in range(n):
        res[i] = array[i] ** 2

    res.sort()

    return res


arr = [-7, -3, -1, 4, 8, 12]
print(square_array2(arr))


#### Mthod 2 -> two-pointer mehtod ####

def square_array3(array):
    n = len(array)
    right, left = 0, n-1
    res =[0]*n

    for k in range( n-1, -1, -1):
        if array[right] ** 2 > array[left]**2:
            res[k] = array[right] ** 2

            right += 1

        else:
            res[k] = array[left] ** 2
            left -=1

    
    return res

arr = [-7, -3, -1, 4, 8, 12]
print(square_array3(arr))

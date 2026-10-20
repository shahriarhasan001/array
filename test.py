import numpy as np
arr=np.array([[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]],dtype=int)
def zig_zag(arr):
    n = len(arr)

    # Upper triangle (including main diagonal)
    for k in range(n):
        i = 0
        j = k
        while j >= 0:
            print(arr[i][j], end=" ")
            i += 1
            j -= 1
        

    # Lower triangle (excluding main diagonal)
    for k in range(1, n):
        i = k
        j = n - 1
        while i < n:
            print(arr[i][j], end=" ")
            i += 1
            j -= 1
a=zig_zag(arr)
print(a)                

#crating 1D array
import numpy as np
arr= np.zeros(5, dtype= int)
#creating 1D array with integers
arr_int= np.array([1,2,3,4,5],dtype=int)
#creating an array with float
arr_float=np.array([1.0,2.0,3.0],dtype=float)
arr_str=np.array(["a","b",'c'], dtype=str)
print(arr,arr_int,arr_float,arr_str)

#reading the 2nd eliment of an array:
print(arr_int[1])
# iteration
for i in arr_int:
   print(i)
for i in range(len(arr_int)):
    print(arr_int[i])  
#resize
def new_array(arr_int,newsize):
    array2=np.zeros(newsize,dtype=int)
    for i in range(len(arr_int)):
        array2[i]=arr_int[i]
    return array2      
result=new_array(arr_int,8)
print(result)
#copy array
def arr(arr_int):
    new_arr=np.zeros(len(arr_int),dtype=int)
    for i in range(len(arr_int)):
        new_arr[i]=arr_int[i]
    return new_arr
result=arr(arr_int)
print(result)
# shifting
def shift_arr(arr_int):
    
    for i in range(len(arr_int)-1):
        arr_int[i]=arr_int[i+1]
    arr_int[len(arr_int)-1]=6   
    return arr_int
result=shift_arr(arr_int)
print(result)  
#right shift 
def shift_right(arr):
    for i in range(len(arr)-1,0,-1):
        
        arr[i]=arr[i-1]          
    arr[0]=6   
    return arr
result=shift_right(arr=[1,2,3])
print(result) 
#rotate array:
def rotate_array(arr):
    x=arr[0]
    for i in range(1,len(arr)):
        arr[i-1]=arr[i]
    arr[len(arr)-1]=x    
    return arr
result=rotate_array(arr=[1,2,3,4,5]) 
print(result)  
#reverse array 
def reversearray(arr):
    newarray=np.zeros(len(arr),dtype=int)
    x=len(arr)-1
    for i in range(len(arr)):
        newarray[x]=arr[i]
        i+=1 
        x-=1
    return newarray
result=reversearray([1,2,3,4,5]) 
print(result)  
#creating 2D array
arr= np.array([[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]],dtype=int)
#printing row wise 
def print_row(arr):
    r,c=arr.shape
    for i in range(r):
        for j in range(c):
            print(arr[i][j],end=" ")
a=print_row(arr)            
#print column wise
def print_column(arr):
    r,c= arr.shape
    for i in range(r):
        for j in range(c):
            print(arr[j][i],end="")
b= print_column(arr)            
#sum
def arr_sum(arr):
    r,c=arr.shape
    sum=0
    for i in range(r):
        for j in range(c):
            sum+=arr[i][j]
    print(sum)
c=arr_sum(arr) 
#sum every row
def sum_row(arr):
    r,c=arr.shape
    new_arr=np.zeros((r,1),dtype=int)
    for i in range(r):
        for j in range(c):
            new_arr[i][0]+=arr[i][j]
    print(new_arr)
d= sum_row(arr)
#summing every colomn
def sum_col(arr):
    r,c= arr.shape
    new_arr=np.zeros((1,r),dtype=int )
    for i in range(r):
        for j in range(c):
            new_arr[0][i]+=arr[j][i]
    print(new_arr)
d=sum_col(arr)
#swapping 2 column:
def swaping_col(arr):
    r,c=arr.shape
    for i in range(r):
        arr[i][0],arr[i][1]=arr[i][1],arr[i][0]
    print(arr)
e= swaping_col(arr)
# swapping the columns of a M*N matrix
def  swap_col(arr):
    r,c=arr.shape
    for i in range(r):
        for j in range(c):
            arr[j][i]=arr[j][r]
            arr[j][i+1]=arr[j][i+2]
                
    return arr

g= swap_col(arr)            
print(g)






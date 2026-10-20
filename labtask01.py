import numpy as np
'''
num1 = np.array([1, 3, 5])
num2 = np.array([2, 4, 6, 7])
f_lst = np.array([0]*7)
i, j = 0, 0
k = 0
while i < len(num1) and j < len(num2):
    if num1[i] < num2[j]:
        f_lst[k] =num1[i]
        i +=1
    elif num2[j] < num1[i]:
        f_lst[k] += num2[j]
        j+=1
    k +=1
while i < len(num1):
    f_lst[k] = num1[i]
    i += 1
    k += 1
while j < len(num2):
    f_lst[k] = num2[j]
    j += 1
    k += 1

def mergeSortedArray(arr1, arr2):
    num1, num2 = arr1, arr2
    print(len(num1), len(num2))
    f_lst = np.array([0]*7)
    i, j = 0, 0
    k = 0
    while i < len(num1) and j < len(num2):
        if num1[i] <= num2[j]:
            f_lst[k] =num1[i]
            i +=1
        elif num2[j] <= num1[i]:
            f_lst[k] = num2[j]
            j+=1
        k +=1
    while i < len(num1):
        f_lst[k] = num1[i]
        i += 1
        k += 1
    while j < len(num2):
        f_lst[k] = num2[j]
        j += 1
        k += 1
    print(f_lst)
    return f_lst

    

#DO NOT CHANGE THE CODE BELOW
a1 = np.array([1, 2, 3])
print(f'Sorted Array 1: {a1}')
a2 = np.array([2, 5, 6])
print(f'Sorted Array 2: {a2}')
returned_value = mergeSortedArray(a1, a2)
print(f'Merged Sorted Array: {returned_value}\n') # This should print [1, 2, 2, 3, 5, 6]
print(returned_value)

print('\n==================================\n')

a3 = np.array([1, 3, 5, 11])
print(f'Sorted Array 3: {a3}')
a4 = np.array([2, 7, 8])
print(f'Sorted Array 4: {a4}')
returned_value = mergeSortedArray(a3, a4)
print(f'Merged Sorted Array: {returned_value}\n') # This should print [1, 2, 3, 5, 7, 8, 11]
print(returned_value)'''
        

import numpy as np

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


print(f_lst)


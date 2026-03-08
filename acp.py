def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        swap = False

        for j in range(0,n-1-i):

            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]  =  arr[j+1],arr[j]
                swap = True
        if swap == False:
            break
n = int(input('Enter the number of values for the array:'))
arr = []
for i in range(n):
    value = int(input('Enter the value:'))
    arr.append(value)

bubble_sort(arr)

print('Sorted Array:')
for i in range(n):
    print('%d' %arr[i],end=' ')
    

        
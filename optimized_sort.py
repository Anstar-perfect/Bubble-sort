def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        swap = False

        for j in range(0,n-i-1):

            if arr[j]>arr[j+1]:
                arr[j],arr[j+1] = arr[j+1],arr[j]
                swap = True

        if swap==False:
            break          

arr = [13,10,9,7,4]
bubble_sort(arr)
print('Sorted Array:')
for i in range(len(arr)):
    print('%d' %arr[i],end=' ')
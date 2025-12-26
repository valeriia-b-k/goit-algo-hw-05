def binary_search_upper_bound(arr, x):
    low = 0
    high = len(arr) - 1
    mid = 0
    iterations = 0
    upper_bound = None

    while low <= high:
        iterations += 1
        mid = (high + low) // 2

        if arr[mid] < x:
            low = mid + 1

        else:
            upper_bound = arr[mid]
            high = mid - 1

    return (iterations, upper_bound)


arr = [0.5, 1.2, 2.7, 3.14, 4.0, 6.8, 10.1]

print(binary_search_upper_bound(arr, 3.14)) 
print(binary_search_upper_bound(arr, 3.0))  
print(binary_search_upper_bound(arr, 11.0)) 
print(binary_search_upper_bound(arr, 0.1)) 

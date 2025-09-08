# To decrement each element in a list by 1 and return the list.
arr = [5, 10, 15, 20, 25]
def decrementList(arr):
    for i in range(len(arr)):
        arr[i] -= 1
    return arr
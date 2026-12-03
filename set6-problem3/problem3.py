def sequential_search(collection, key, count=0):
    if count == len(collection):
        return False
    if collection[count] == key:
        return True
    else:
        count += 1
        return sequential_search(collection, key, count)



# 1. O(1)
# 2. O(1)
# 3. The space complexity would improve as the stack isn't going to grow dependent on the n.
# The time complexity however would not change as all elements will still have to be checked.



def binary_search(collection, key, low=0, high=None):
    if high is None:
        high = len(collection) - 1

    if high < low:
        return False

    mid = (low + high) // 2

    if key == collection[mid]:
        return True
    elif key > collection[mid]:
        return binary_search(collection, key, mid + 1, high)
    else:
        return binary_search(collection, key, low, mid - 1)

#1 O(1)
#2 O(1)
#3 This is the same as the previous question, so the space complexity would improve but not the time.



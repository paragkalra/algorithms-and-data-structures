# Use two pointers such that second pointer is always ahead of first pointer.
# First pointer starts at a random index and second pointer starts at the next index.
# Traversal stops when the second pointer reaches the index where the first pointer started.
import random
def two_pointer_traversal(arr: list[int]):
    n = len(arr)
    i = random.randint(0, n - 1)
    j = (i + 1) % n
    start_index = i
    while j != start_index:
        print(arr[i], arr[j])
        i = j
        j = (j + 1) % n


if __name__ == "__main__":
    print("First traversal")
    two_pointer_traversal([1, 2, 3, 4, 5])
    print("Second traversal")
    two_pointer_traversal([1, 2, 3, 4, 5, 6])
    print("Third traversal")
    two_pointer_traversal([1, 2, 3, 4, 5, 6, 7])
    
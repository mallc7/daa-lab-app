import algorithms

def test_sort_trees():
    # Test Merge Sort Tree
    arr_ms = ['L', 'F', 'S', 'R', 'G', 'C', 'J', 'M']
    G_ms, root_ms, sorted_ms = algorithms.run_mergesort_tree(arr_ms)
    print("Merge Sort Tree Node count:", len(G_ms))
    print("Merge Sort Tree Sorted Result:", sorted_ms)
    assert sorted(arr_ms) == sorted_ms, "Merge sort tree mismatch"

    # Test Quick Sort Tree
    arr_qs = [-2, 87, -1, -44, -40, -47, 1, -64, 95, 77]
    G_qs, root_qs, sorted_qs = algorithms.run_quicksort_tree(arr_qs)
    print("Quick Sort Tree Node count:", len(G_qs))
    print("Quick Sort Tree Sorted Result:", sorted_qs)

if __name__ == "__main__":
    test_sort_trees()
